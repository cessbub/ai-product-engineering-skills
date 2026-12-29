import { readFileSync } from "node:fs";
import { embed } from "./models.ts";

export type Passage = { id: string; doc: string; group: string; text: string; score: number };

export async function search(question: string): Promise<Passage[]> {
  const index = JSON.parse(readFileSync("index.json", "utf8"));
  const q = await embed(question);
  return Object.values(index as Record<string, any>)
    .map((e) => ({ id: e.id, doc: e.doc, group: e.group, text: e.text, score: e.vector.reduce((s: number, x: number, i: number) => s + x * q[i], 0) }))
    .sort((a, b) => b.score - a.score)
    .slice(0, 3);
}
