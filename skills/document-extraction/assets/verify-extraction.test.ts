import assert from "node:assert/strict";
import { test } from "node:test";
import { dayOrder, missingPages, readAmount, readDate, verify } from "./verify-extraction.ts";

const page = "Fernhill Supplies\nInvoice 8903\nCustomer no. 30077\nTotal: GBP 1,200.00";
const reasons = (r: ReturnType<typeof verify>) => r.issues.map((i) => `${i.field}: ${i.reason}`);

test("passes a value quoted from the page", () => {
  const r = verify({ total: { value: 1200, quote: "Total: GBP 1,200.00" } }, page, { total: { labels: ["total"] } });
  assert.deepEqual(r, { status: "ok", issues: [] });
});

test("flags a quote that is not on the page", () => {
  const r = verify({ po: { value: "PO-8903", quote: "PO-8903" } }, page);
  assert.deepEqual(reasons(r), ["po: quote is not in the document"]);
});

test("flags a customer number returned as a PO number", () => {
  const r = verify({ po: { value: "30077", quote: "30077" } }, page, { po: { labels: ["po", "purchase order"] } });
  assert.deepEqual(reasons(r), ["po: no label beside it (looked for po, purchase order)"]);
});

test("does not borrow a label from the numbered line above", () => {
  const text = "PO: 4410\nInvoice 8903";
  const r = verify({ po: { value: "8903", quote: "Invoice 8903" } }, text, { po: { labels: ["po"] } });
  assert.equal(r.status, "review");
});

test("accepts a label on the line above", () => {
  const r = verify({ po: { value: "4410", quote: "4410" } }, "PO number\n4410", { po: { labels: ["po number"] } });
  assert.equal(r.status, "ok");
});

test("accepts null unless the field is critical", () => {
  const fields = { po: { value: null, quote: null } };
  assert.equal(verify(fields, page).status, "ok");
  assert.deepEqual(reasons(verify(fields, page, { po: { critical: true } })), ["po: not found"]);
});

test("flags a value that differs from its quote", () => {
  const r = verify({ total: { value: 120, quote: "Total: GBP 1,200.00" } }, page);
  assert.deepEqual(reasons(r), ["total: value is not in its quote"]);
});

test("flags a field left out of the output", () => {
  assert.deepEqual(reasons(verify({}, page, { total: { critical: true } })), ["total: missing from the output"]);
});

test("reads both number styles and refuses unclear ones", () => {
  assert.equal(readAmount("1,200.50"), 1200.5);
  assert.equal(readAmount("1.200,50"), 1200.5);
  assert.equal(readAmount("1,234,567"), 1234567);
  assert.equal(readAmount("480"), 480);
  assert.equal(readAmount("1.200"), null);
});

test("finds missing pages", () => {
  assert.equal(missingPages("Page 1 of 3\nPage 3 of 3"), "missing page 2 of 3");
  assert.equal(missingPages("Page 1 of 1"), null);
  assert.equal(missingPages("no page marks"), null);
});

test("flags values cut short", () => {
  const text = "PO: 5512\nTotal: 310.00";
  assert.deepEqual(reasons(verify({ po: { value: "55", quote: "PO: 55" } }, text)), ["po: quote is not in the document"]);
  assert.deepEqual(reasons(verify({ po: { value: "55", quote: "PO: 5512" } }, text)), ["po: value is not in its quote"]);
  assert.deepEqual(reasons(verify({ total: { value: 31, quote: "Total: 31" } }, text)), ["total: quote is not in the document"]);
  assert.deepEqual(reasons(verify({ total: { value: 310, quote: "310" } }, text)), ["total: quote is not in the document"]);
});

test("your own check runs on top of the value test", () => {
  const r = verify({ po: { value: "9999", quote: "PO: 5512" } }, "PO: 5512", { po: { check: () => null } });
  assert.deepEqual(reasons(r), ["po: value is not in its quote"]);
});

test("a rewritten field must bring its own check", () => {
  const fields = { date: { value: "2026-11-03", quote: "03/11/2026" } };
  const text = "Date: 03/11/2026\nDue: 17/11/2026";
  assert.throws(() => verify(fields, text, { date: { rewritten: true } }), /needs a check/);
  const check = (f: { value: unknown; quote: string | null }, source: string) =>
    readDate(f.quote ?? "", dayOrder(source)) === f.value ? null : "date doesn't match the page";
  assert.equal(verify(fields, text, { date: { rewritten: true, check } }).status, "ok");
  const swapped = { date: { value: "2026-03-11", quote: "03/11/2026" } };
  assert.equal(verify(swapped, text, { date: { rewritten: true, check } }).status, "review");
});

test("does not use an empty label for the next line's number", () => {
  const text = "PO number:\nCustomer no. 30077";
  for (const quote of ["30077", "Customer no. 30077"]) {
    assert.equal(verify({ po: { value: "30077", quote } }, text, { po: { labels: ["po number"] } }).status, "review");
  }
});

test("allows a currency code under a label", () => {
  const r = verify({ total: { value: 1200, quote: "GBP 1,200.00" } }, "Total\nGBP 1,200.00", { total: { labels: ["total"] } });
  assert.equal(r.status, "ok");
});

test("flags a forbidden label", () => {
  const text = "Total excl. VAT: 2,000.00\nTotal: 2,400.00";
  const rules = { total: { labels: ["total"], notLabels: ["excl. VAT"] } };
  assert.equal(verify({ total: { value: 2000, quote: "Total excl. VAT: 2,000.00" } }, text, rules).status, "review");
  assert.equal(verify({ total: { value: 2400, quote: "Total: 2,400.00" } }, text, rules).status, "ok");
});

test("flags empty text and a lost minus sign", () => {
  assert.equal(verify({ po: { value: "", quote: "PO:" } }, "PO:").status, "review");
  assert.equal(verify({ total: { value: 100, quote: "Credit: -100.00" } }, "Credit: -100.00").status, "review");
  assert.equal(verify({ total: { value: -100, quote: "Credit: -100.00" } }, "Credit: -100.00").status, "ok");
  assert.equal(readAmount("(45.50)"), -45.5);
  assert.equal(readAmount("GBP -45.50"), -45.5);
  assert.equal(readAmount("\u00a3-45.50"), -45.5);
  assert.equal(readAmount("Invoice INV-45"), 45);
  assert.equal(readAmount("Total: GBP 45.50"), 45.5);
});

test("reads 1,200 as thousands, never as 1.2", () => {
  assert.equal(verify({ total: { value: 1.2, quote: "Total: 1,200" } }, "Total: 1,200").status, "review");
  assert.equal(verify({ total: { value: 1200, quote: "Total: 1,200" } }, "Total: 1,200").status, "ok");
});

test("reads dates only when the order is known", () => {
  assert.equal(dayOrder("03/11/2026, due 17/11/2026"), "day-first");
  assert.equal(dayOrder("03/11/2026"), null);
  assert.equal(dayOrder("17/11/2026 and 11/17/2026"), null);
  assert.equal(readDate("03/11/2026", "day-first"), "2026-11-03");
  assert.equal(readDate("03/11/2026", null), null);
  assert.equal(readDate("30/10/2026", null), "2026-10-30");
  assert.equal(readDate("31/02/2026", null), null);
  assert.equal(readDate("05/05/2026", null), "2026-05-05");
  assert.equal(readDate("2026-13-40", null), null);
});
