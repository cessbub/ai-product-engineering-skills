import { DatabaseSync } from "node:sqlite";

export function openDb(path = "intake.db") {
  const db = new DatabaseSync(path);
  db.exec(`
    CREATE TABLE IF NOT EXISTS suppliers (code TEXT PRIMARY KEY, name TEXT);
    CREATE TABLE IF NOT EXISTS invoices (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      source_id TEXT,
      supplier TEXT,
      invoice_date TEXT,
      po_number TEXT,
      total REAL,
      export_amount REAL,
      raw_text TEXT,
      received_date TEXT
    );
    CREATE TABLE IF NOT EXISTS state (key TEXT PRIMARY KEY, value TEXT);
    INSERT OR IGNORE INTO suppliers VALUES ('FERN', 'Fernhill Supplies'), ('OAKL', 'Oakley Lifts'), ('BRID', 'Bridgewater Cleaning');
  `);
  return db;
}
