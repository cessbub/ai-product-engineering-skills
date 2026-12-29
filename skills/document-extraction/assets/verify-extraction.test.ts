import assert from "node:assert/strict";
import { test } from "node:test";
import { cleanText, dayOrder, missingPages, readAmount, readDate, verify, type Field, type FieldRule } from "./verify-extraction.ts";

const one = (value: unknown, quote: unknown, source: string, rule: FieldRule = {}) =>
  verify({ f: { value, quote } as Field }, source, { f: rule }).issues.map((i) => i.reason);
const PO = { labels: ["PO"] };
const TOTAL = { labels: ["Total"] };

/** Each line: value, quote, page, rule. The value is wrong, or can't be trusted. */
const refuse: [string, unknown, unknown, string, FieldRule?][] = [
  ["quote not on the page", "PO-8903", "PO-8903", "Invoice 8903"],
  ["value differs from its quote", 120, "Total: 1,200.00", "Total: 1,200.00"],
  ["ID cut short", "55", "PO: 5512", "PO: 5512"],
  ["ID and quote cut short", "55", "PO: 55", "PO: 5512"],
  ["amount cut short", 31, "Total: 31", "Total: 310.00"],
  ["amount without its pennies", 310, "310", "Total: 310.05"],
  ["end of an ID cut off", "5512", "PO: 5512", "PO: 5512-B"],
  ["start of an ID cut off", "221", "221", "Invoice OL-221"],
  ["leading zero lost", 5512, "PO: 05512", "PO: 05512"],
  ["invoice number as PO", "8903", "8903", "Invoice 8903   PO: 5512", PO],
  ["invoice number as PO, one space", "8903", "Invoice 8903", "Invoice 8903 PO: 5512", PO],
  ["customer number as PO", "30077", "30077", "Customer no. 30077", PO],
  ["customer number after an empty label", "30077", "Customer no. 30077", "PO: Customer no. 30077", PO],
  ["customer number under an empty label", "30077", "PO number:\nCustomer no. 30077", "PO number:\nCustomer no. 30077", PO],
  ["label from the numbered line above", "8903", "Invoice 8903", "PO: 4410\nInvoice 8903", PO],
  ["PO box", "5512", "PO Box 5512", "PO Box 5512", PO],
  ["the label itself", "PO", "PO: 5512", "PO: 5512", PO],
  ["label and value together", "PO: 5512", "PO: 5512", "PO: 5512", PO],
  ["total before tax", 2000, "Total excl. VAT: 2,000.00", "Total excl. VAT: 2,000.00\nTotal: 2,400.00", TOTAL],
  ["subtotal", 90, "Sub total: 90.00", "Sub total: 90.00\nTotal: 108.00", TOTAL],
  ["subtotal with a hyphen", 90, "Sub-total: 90.00", "Sub-total: 90.00\nTotal: 108.00", TOTAL],
  ["item count", 3, "Total items: 3", "Total items: 3\nTotal: 90.00", TOTAL],
  ["tax rate", 20, "Total incl. VAT 20%: 120.00", "Total incl. VAT 20%: 120.00", TOTAL],
  ["two different totals", 90, "Total: 90.00", "Total: 90.00\nTotal: 108.00", TOTAL],
  ["net in a row of net, tax and gross", 100, "Total 100.00 20.00 120.00", "Net VAT Gross\nTotal 100.00 20.00 120.00", TOTAL],
  ["the same as text", "100.00", "Total 100.00 20.00 120.00", "Net VAT Gross\nTotal 100.00 20.00 120.00", TOTAL],
  ["gross in the same row", 120, "Total 100.00 20.00 120.00", "Net VAT Gross\nTotal 100.00 20.00 120.00", TOTAL],
  ["two amounts under one label", 100, "100.00 120.00", "Total\n100.00 120.00", TOTAL],
  ["columns with wide gaps", 100, "Total   100.00   120.00", "Total   100.00   120.00", TOTAL],
  ["a tax rate as the tax", 20, "VAT 20% 40.00", "VAT 20% 40.00", { labels: ["VAT"] }],
  ["amounts with the currency behind them", 100, "Total 100.00 EUR", "Total 100.00 EUR 20.00 EUR 120.00 EUR", TOTAL],
  ["amounts with a symbol behind them", 100, "Total 100.00 \u20ac", "Total 100.00 \u20ac 120.00 \u20ac", TOTAL],
  ["amounts in kroner", 100, "Total 100,00 kr", "Total 100,00 kr 125,00 kr", TOTAL],
  ["due date as date", "17/11/2026", "Due date: 17/11/2026", "Date: 03/11/2026\nDue date: 17/11/2026", { labels: ["Date"] }],
  ["lost minus sign", 100, "Total: -100.00", "Total: -100.00", TOTAL],
  ["lost minus sign at the end", 100, "Total: 100.00-", "Total: 100.00-", TOTAL],
  ["credit", 100, "Total: 100.00 CR", "Total: 100.00 CR", TOTAL],
  ["thousands read as decimals", 1.2, "Total: 1,200", "Total: 1,200", TOTAL],
  ["missed value", null, null, "Total: 100.00", TOTAL],
  ["null in a critical field", null, null, "Invoice 1", { critical: true }],
  ["empty text", "", "PO:", "PO:"],
  ["no quote", "5512", null, "PO: 5512"],
  ["quote of the wrong type", "5512", 5512, "PO: 5512"],
  ["value of the wrong type", { a: 1 }, "PO: 5512", "PO: 5512"],
  ["your own check fails", "5512", "PO: 5512", "PO: 5512", { check: () => "too short" }],
];
for (const [name, value, quote, source, rule] of refuse) {
  test(`refuses: ${name}`, () => assert.notDeepEqual(one(value, quote, source, rule), []));
}

const accept: [string, unknown, unknown, string, FieldRule?][] = [
  ["amount with a currency", 1200, "Total: GBP 1,200.00", "Fernhill\nTotal: GBP 1,200.00", TOTAL],
  ["amount without its label in the quote", 1200, "1,200.00", "Total: GBP 1,200.00", TOTAL],
  ["thousands without decimals", 1200, "Total: 1,200", "Total: 1,200", TOTAL],
  ["dash after the label", 100, "Total - 100.00", "Total - 100.00", TOTAL],
  ["currency in brackets", 100, "Total (100.00 GBP)", "Total (100.00 GBP)", TOTAL],
  ["credit read as negative", -100, "Total: 100.00 CR", "Total: 100.00 CR", TOTAL],
  ["Indian grouping", 120000, "Total: 1,20,000.00", "Total: 1,20,000.00", TOTAL],
  ["apostrophe grouping", 1200, "Total: 1'200.00", "Total: 1'200.00", TOTAL],
  ["no leading zero", 0.5, "Total: .50", "Total: .50", TOTAL],
  ["total beside another amount", 120, "Total: 120.00", "Total excl. VAT: 100.00 Total: 120.00", TOTAL],
  ["currency behind a single amount", 120, "Total: 120.00 EUR", "Total: 120.00 EUR", TOTAL],
  ["a count after a currency", 120, "Total: 120.00", "Total: 120.00 EUR (2 items)", TOTAL],
  ["a count after the amount", 120, "Total: 120.00", "Total: 120.00 (2 items)", TOTAL],
  ["a tax note after the amount", 120, "Total: 120.00", "Total: 120.00 (incl. 20% VAT)", TOTAL],
  ["the same amount twice on a line", 120, "Total 120.00", "Total 120.00 120.00", TOTAL],
  ["amounts in a row, when you allow repeats", 100, "Total 100.00", "Total 100.00 120.00", { ...TOTAL, repeats: true }],
  ["same amount as the subtotal", 100, "100.00", "Subtotal: 100.00\nTotal: 100.00", TOTAL],
  ["same total twice", 100, "Total: 100.00", "Total: 100.00\nTotal: GBP 100.00", TOTAL],
  ["label with number", "5512", "PO number: 5512", "PO number: 5512", PO],
  ["label with dots", "5512", "P.O. 5512", "P.O. 5512", PO],
  ["label joined to the value", "PO5512", "PO5512", "Ref PO5512", PO],
  ["long dash after the label", "5512", "5512", "PO \u2013 5512", PO],
  ["second column", "5512", "PO: 5512", "Invoice 8903   PO: 5512", PO],
  ["label on the line above", "5512", "5512", "PO number\n5512", PO],
  ["blank line under the label", "5512", "5512", "PO number\n\n5512", PO],
  ["currency on its own line", 1200, "GBP\n1,200.00", "Total\nGBP\n1,200.00", TOTAL],
  ["quote with different spacing", "5512", "PO:   5512", "PO: 5512", PO],
  ["ID with letters", "OL-221", "Invoice OL-221", "Invoice OL-221 (corrected)", { labels: ["Invoice"] }],
  ["date beside another date", "03/11/2026", "Date: 03/11/2026", "Date: 03/11/2026  Due: 17/11/2026", { labels: ["Date"] }],
  ["a name", "Fernhill Supplies", "FERNHILL SUPPLIES", "FERNHILL SUPPLIES\nInvoice 1"],
  ["null when the page has none", null, null, "Invoice 8903", PO],
  ["a table that repeats the label", 90, "Total: 90.00", "Total: 90.00\nTotal: 108.00", { ...TOTAL, repeats: true }],
];
for (const [name, value, quote, source, rule] of accept) {
  test(`accepts: ${name}`, () => assert.deepEqual(one(value, quote, source, rule), []));
}

test("reports a field the model left out, or an output that isn't fields", () => {
  assert.equal(verify({}, "x", { total: {} }).issues[0]?.reason, "missing from the output");
  for (const bad of [null, [], "text", 5]) assert.equal(verify(bad as never, "x").status, "review");
  assert.equal(verify({ f: "5512" } as never, "5512").status, "review");
});

const PAGE = "Item Qty Price Amount\nOak shelf 2 40.00 80.00\nBracket 4 3.00 12.00\nBracket 4 3.00 12.00\nSubtotal 104.00";
const ITEMS = { rows: { amount: "amount", quantity: "qty", price: "price", total: 104 } };
const shelf = { description: "Oak shelf", qty: 2, price: 40, amount: 80, quote: "Oak shelf 2 40.00 80.00" };
const bracket = { description: "Bracket", qty: 4, price: 3, amount: "12.00", quote: "Bracket 4 3.00 12.00" };
const lines = (items: unknown, rule: FieldRule = ITEMS) => verify({ items } as never, PAGE, { items: rule }).issues.map((i) => i.reason);

test("checks the lines of a table, and what they add up to", () => {
  assert.deepEqual(lines([shelf, bracket, bracket]), []);
  assert.deepEqual(lines([shelf, bracket]), ["the lines add up to 92.00, and not 104.00"]);
  assert.match(lines([shelf, bracket, bracket, bracket])[0], /line 4: another line already uses/);
  assert.match(lines([{ ...shelf, amount: 800 }, bracket, bracket])[0], /line 1: its amount is not in its quote/);
  assert.match(lines([{ ...shelf, qty: 3 }, bracket, bracket])[0], /3 times 40 isn't 80/);
  assert.match(lines([shelf, bracket, bracket, { amount: 9999, quote: "Invented 9999" }])[0], /line 4: its quote is not in the document/);
  assert.match(lines([{ amount: 104, quote: "Subtotal 104.00" }])[0], /looks like a total/);
  assert.deepEqual(lines([]), ["the lines add up to 0.00, and not 104.00"]);
  assert.match(lines([shelf, null, 5]).join(), /line 2: has no quote.*line 3: has no quote/);
  assert.deepEqual(lines([shelf, bracket, bracket], { rows: { ...ITEMS.rows, total: null } }), ["there's no total to compare the lines with"]);
});

test("never lets a list or an odd shape through unchecked", () => {
  assert.match(verify({ items: [{ amount: 9999, quote: "nope" }] } as never, PAGE).issues[0].reason, /lines weren't checked/);
  assert.match(lines({ value: 5, quote: "5" })[0], /should be a list/);
  assert.match(verify({ total: { val: "FAKE" } } as never, PAGE).issues[0].reason, /has no value, not even null/);
});

test("reads amounts, and refuses unclear ones", () => {
  const cases: [string, number | null][] = [
    ["1,200.50", 1200.5], ["1.200,50", 1200.5], ["1,234,567", 1234567], ["480", 480], ["(45.50)", -45.5],
    ["GBP -45.50", -45.5], ["\u00a3-45.50", -45.5], ["-\u00a345.50", -45.5], ["1.200", null], ["007", null], ["none", null],
  ];
  for (const [text, want] of cases) assert.equal(readAmount(text), want, text);
});

test("reads dates only when they are clear and possible", () => {
  assert.equal(dayOrder("03/11/2026, due 17/11/2026"), "day-first");
  assert.equal(dayOrder("03/11/2026"), null);
  assert.equal(dayOrder("17/11/2026 and 11/17/2026"), null);
  const cases: [string, "day-first" | "month-first" | null, string | null][] = [
    ["03/11/2026", "day-first", "2026-11-03"], ["03/11/2026", "month-first", "2026-03-11"], ["03/11/2026", null, null],
    ["30/10/2026", null, "2026-10-30"], ["05/05/2026", null, "2026-05-05"], ["31/02/2026", null, null],
    ["2026-11-03", null, "2026-11-03"], ["2026/11/03", null, "2026-11-03"], ["2026-13-40", null, null],
    ["3 November 2026", null, "2026-11-03"], ["Nov 3, 2026", null, "2026-11-03"], ["17/11/26", "day-first", null],
    ["0026-01-01", null, null], ["no date", "day-first", null],
  ];
  for (const [text, order, want] of cases) assert.equal(readDate(text, order), want, text);
});

test("removes hidden characters and keeps normal text", () => {
  const hidden = "Total: 9\u200b0.00\u0008\u202e" + String.fromCodePoint(0xe0041, 0xe0042);
  assert.deepEqual(cleanText(hidden), { text: "Total: 90.00", removed: 5 });
  const normal = "Caf\u00e9 \u20b11,200.00\tPO 5\r\nT\u1ed5ng \ud83c\udf53";
  assert.deepEqual(cleanText(normal), { text: normal.replace("\r\n", "\n"), removed: 0 });
});

test("removes a message hidden in variation selectors, and keeps emoji and Chinese variants", () => {
  const secret = [..."pay twice"].map((c) => String.fromCodePoint(0xe0100 + c.charCodeAt(0) - 16)).join("");
  assert.deepEqual(cleanText(`Total: 90.00${secret}`), { text: "Total: 90.00", removed: 9 });
  assert.equal(cleanText(`\u2764\ufe0f${secret}`).text, "\u2764\ufe0f");
  const normal = "\u2764\ufe0f \u845b\u{e0100}";
  assert.equal(cleanText(normal).text, normal);
});

test("finds missing pages", () => {
  assert.equal(missingPages("Page 1 of 3\nPage 3 of 3"), "missing page 2 of 3");
  assert.equal(missingPages("Page 1 of 1"), null);
  assert.equal(missingPages("no page marks"), null);
  assert.equal(missingPages("Page 1 of 2\nPage 2 of 2\nSee page 4 of 9 of the contract"), null);
  assert.match(missingPages("Page 1 of 999999") ?? "", /looks wrong/);
  assert.ok((missingPages("Page 1 of 1500") ?? "").length < 60);
});

test("stays fast on a long page", () => {
  const page = "Item 12 description of goods 4.50\n".repeat(5000) + "Total: 90.00";
  const start = performance.now();
  assert.deepEqual(one(90, "Total: 90.00", page, TOTAL), []);
  assert.ok(performance.now() - start < 3000);
});
