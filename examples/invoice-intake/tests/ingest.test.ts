import assert from "node:assert/strict";
import { test } from "node:test";
import { openDb } from "../src/db.ts";
import { ingest } from "../src/ingest.ts";

test("saves invoices from the export", async () => {
  const db = openDb(":memory:");
  const saved = await ingest(db, "data/export-1.csv");
  assert.ok(saved > 0);
});
