import { readFileSync } from "node:fs";
import type { DatabaseSync } from "node:sqlite";
import { extract } from "./extract.ts";

type Row = Record<string, string>;

function readCsv(path: string): Row[] {
  const [head, ...lines] = readFileSync(path, "utf8").trim().split("\n");
  const names = head.split(",");
  return lines.map((l) => Object.fromEntries(l.split(",").map((v, i) => [names[i], v])));
}

export async function ingest(db: DatabaseSync, exportPath: string) {
  const last = db.prepare("SELECT value FROM state WHERE key = 'last_run'").get() as { value: string } | undefined;
  const since = last?.value ?? "";
  const rows = readCsv(exportPath).filter((r) => r.updated_at > since);
  if (rows.length === 0) return 0;

  // remember where we got to
  const newest = rows.map((r) => r.updated_at).sort().at(-1)!;
  db.prepare("INSERT OR REPLACE INTO state VALUES ('last_run', ?)").run(newest);

  let saved = 0;
  for (const row of rows) {
    try {
      const text = readFileSync(`data/inbox/${row.file}`, "utf8");
      const supplier = db.prepare("SELECT name FROM suppliers WHERE code = ?").get(row.supplier_code) as { name: string };
      const fields = await extract(text);
      db.prepare(
        `INSERT INTO invoices (source_id, supplier, invoice_date, po_number, total, export_amount, raw_text, received_date)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
      ).run(
        row.id,
        supplier.name,
        fields.invoice_date,
        fields.po_number,
        fields.total,
        Number(row.amount || 0),
        text,
        new Date().toISOString().slice(0, 10),
      );
      saved++;
    } catch (err) {
      console.log("skipping", row.id, (err as Error).message);
    }
  }
  return saved;
}
