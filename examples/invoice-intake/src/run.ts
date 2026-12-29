import { openDb } from "./db.ts";
import { ingest } from "./ingest.ts";

const file = process.argv[2] ?? "data/export-1.csv";
const saved = await ingest(openDb(), file);
console.log(`done, saved ${saved} invoices`);
