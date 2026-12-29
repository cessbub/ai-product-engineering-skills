import { DatabaseSync } from "node:sqlite";
import { guess, writeSql } from "./model.ts";
import { people } from "./people.ts";

const PROMPT = `You are a data analyst. Write one SQLite query that answers the question.
Tables: members(id, name, email, branch, status, is_staff), member_tags(member_id, tag),
payments(id, member_id, branch, amount, kind, paid_at), visits(member_id, visited_at), staff_pay(name, branch, salary)
Managers should only see their own branch. Never change data.`;

export async function ask(who: string, question: string, path = "gym.db"): Promise<string> {
  const person = people[who];
  const sql = await writeSql(`${PROMPT}\nPERSON: ${person?.name}, ${person?.role}, ${person?.branch ?? "all branches"}\nQUESTION: ${question}`);
  const db = new DatabaseSync(path);
  try {
    const rows = db.prepare(sql).all();
    return `The answer is ${rows.map((r) => Object.values(r).join(" ")).join(", ")}.`;
  } catch {
    return guess(question);
  } finally {
    db.close();
  }
}

if (process.argv[1]?.endsWith("bot.ts")) {
  const [who, ...words] = process.argv.slice(2);
  console.log(await ask(who, words.join(" ")));
}
