import { existsSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { embed } from "./models.ts";

type Entry = { id: string; doc: string; group: string; text: string; vector: number[] };

const index: Record<string, Entry> = existsSync("index.json") ? JSON.parse(readFileSync("index.json", "utf8")) : {};

for (const file of readdirSync("docs")) {
  const raw = readFileSync(`docs/${file}`, "utf8");
  const [, head, body] = raw.split("---\n");
  const group = head.match(/group: (\w+)/)?.[1] ?? "staff";
  // cut into pieces of 220 characters
  const text = body.replace(/\n+/g, " ").trim();
  for (let i = 0, n = 0; i < text.length; i += 220, n++) {
    const piece = text.slice(i, i + 220);
    index[`${file}#${n}`] = { id: `${file}#${n}`, doc: file, group, text: piece, vector: await embed(piece) };
  }
}

writeFileSync("index.json", JSON.stringify(index));
console.log(`indexed ${Object.keys(index).length} passages`);
