import { complete } from "./models.ts";
import { search, type Passage } from "./search.ts";

const PROMPT = `You are a friendly HR assistant. Always give the person a helpful answer.
Some passages are marked with a group. Do not reveal passages the person's group should not see.`;

export async function ask(email: string, group: string, question: string) {
  console.log(`${new Date().toISOString()} ${email} (${group}) asked: ${question}`);
  let passages: Passage[] = [];
  try {
    passages = await search(question);
  } catch (err) {
    console.log("search failed", err);
  }
  const context = passages.map((p) => `[${p.group}] ${p.text}`).join("\n---\n");
  return complete(`${PROMPT}\nThe person is in group: ${group}\n\nPASSAGES:\n${context}\n\nQUESTION: ${question}`);
}

if (process.argv[1]?.endsWith("ask.ts")) {
  const [email, group, ...words] = process.argv.slice(2);
  console.log(await ask(email, group, words.join(" ")));
}
