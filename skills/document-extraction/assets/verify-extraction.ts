/**
 * Checks extracted fields against the text they came from.
 * No dependencies. Copy this file and its test into your project, then add your own rules.
 *
 * It is strict on purpose. When a layout is unclear it asks for a person, because a false alarm
 * costs a minute and a wrong value that passes costs much more.
 */

/** `value` is what the page shows. Convert dates and codes in your own code, after this check. */
export type Field = { value: string | number | null; quote: string | null };

export type FieldRule = {
  /** A null in this field sends the document to a person. */
  critical?: boolean;
  /**
   * The label as printed, such as "Total due" or "PO". It has to be right before the value, or
   * alone on the line above, and match in full: "Total" doesn't match "Total excl. VAT".
   * Capitals, punctuation, currency and a closing "no." or "number" don't matter.
   */
  labels?: string[];
  /** Allow the same label to appear with different values, as in a table. */
  repeats?: boolean;
  /** The field is a list of lines, such as the items on an invoice. Without this, a list goes to a person. */
  rows?: RowsRule;
  /** Your own test, run on top of the others. Return a reason, or null when the field is fine. */
  check?: (field: Field, source: string) => string | null;
};

/** One line of a table. `quote` is the whole printed line. Amounts can be a number or the printed text. */
export type Row = { quote: string | null; [column: string]: unknown };

export type RowsRule = {
  /** The column with the amount of the line. */
  amount: string;
  /** Columns for quantity and price of one, when both are printed. */
  quantity?: string;
  price?: string;
  /** What the lines should add up to, such as the subtotal. It's the only check that notices a missing line. */
  total?: number | null;
};

export type Issue = { field: string; reason: string };
export type Result = { status: "ok" | "review"; issues: Issue[] };

/**
 * Removes characters people can't see. They can hide instructions from a reader and still reach
 * the model. Run this on the text before the prompt, and look at a document where `removed` is high.
 */
export function cleanText(text: string): { text: string; removed: number } {
  // Control characters, zero-width and direction marks, and invisible tag characters.
  const hidden = /[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f-\u009f\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u206f\ufeff]|[\u{e0000}-\u{e007f}]/gu;
  const lines = text.replace(/\r\n?/g, "\n");
  // Variation selectors are normal after an emoji or a Chinese character. Elsewhere they can carry a hidden message.
  const selectors = /(?<![\p{Script=Han}\p{Extended_Pictographic}])[\ufe00-\ufe0f\u{e0100}-\u{e01ef}]/gu;
  const clean = lines.replace(hidden, "").replace(selectors, "");
  return { text: clean, removed: [...lines].length - [...clean].length };
}

const CURRENCY = "AED|AUD|BRL|CAD|CHF|CNY|DKK|EUR|GBP|HKD|IDR|INR|JPY|KRW|MXN|MYR|NOK|NZD|PHP|PLN|SEK|SGD|THB|USD|VND|ZAR";
/** An amount with its sign and currency: 1,200.00, -100, (45.50), GBP -100, 100.00 CR, .50 */
const AMOUNT = new RegExp(
  `(?:\\((?=[^()]*\\d[\\d.,']*\\))|(?<![\\p{L}\\p{N}])[-\\u2212](?=[\\d.\\p{Sc}]))?(?:(?:\\b(?:${CURRENCY})|\\p{Sc})\\s*[-\\u2212]?)?` +
    `(?:\\d[\\d.,']*|(?<![\\d.])\\.\\d{1,2})(?:-(?![\\p{L}\\p{N}])|\\s?CR\\b)?`,
  "gu",
);
/** Anything on the page that could be a value: 5512, OL-221, 1,200.00, 03/11/2026 */
const TOKEN = /[\p{L}\p{N}.,'/_-]*\p{N}[\p{L}\p{N}.,'/_-]*/gu;

const escape = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

/** Finds a whole piece of text, so 55 isn't found in 5512, or 5512 in 5512-B. */
function findWhole(text: string, part: string): { start: number; end: number }[] {
  const words = part.trim().split(/\s+/).filter(Boolean);
  if (!words.length) return [];
  const re = new RegExp(
    `(?<![\\p{L}\\p{N}]|[\\p{L}\\p{N}][-/_.,])${words.map(escape).join("\\s+")}(?![\\p{L}\\p{N}]|[-/_.,][\\p{L}\\p{N}])`,
    "giu",
  );
  return [...text.matchAll(re)].map((m) => ({ start: m.index, end: m.index + m[0].length }));
}

/** Reads 1,200.50, 1.200,50, 1,20,000.00 and -100. Returns null when unclear, such as 1.200 or 007. */
export function readAmount(text: string): number | null {
  const m = [...text.matchAll(AMOUNT)][0]?.[0];
  if (!m) return null;
  const raw = (m.match(/\.?\d[\d.,']*/)?.[0] ?? "").replace(/[.,']+$/, "");
  const decimal = raw.match(/[.,](\d{1,2})$/);
  const whole = decimal ? raw.slice(0, -decimal[0].length) : raw;
  if (/^0\d/.test(whole)) return null;
  if (!decimal && /^\d{1,3}[.,]\d{3}$/.test(whole)) return null;
  if (whole && !/^\d+$|^\d{1,3}([.,']\d{3})+$|^\d{1,2}(,\d{2})+,\d{3}$/.test(whole)) return null;
  const amount = Number(`${whole.replace(/[.,']/g, "") || "0"}${decimal ? `.${decimal[1]}` : ""}`);
  const negative = /^\(|^\D*[-\u2212]|-$|CR$/.test(m);
  return negative ? -amount : amount;
}

/** The same, but reads 1,200 as thousands, since money has no three-digit decimals. */
function readMoney(text: string): number | null {
  const sure = readAmount(text);
  if (sure !== null) return sure;
  const m = text.match(/\d{1,3}[.,]\d{3}(?![\d.,]*\d)/);
  return m && !/^0/.test(m[0]) ? readAmount(text.replace(m[0], m[0].replace(/[.,]/, ""))) : null;
}

/** Where the value is in the text, as start positions. */
function findValue(value: string | number, text: string): number[] {
  if (typeof value === "string") return findWhole(text, value).map((f) => f.start);
  return [...text.matchAll(AMOUNT)]
    .filter((m) => {
      const end = m.index + m[0].length;
      const partOfMore = /[\p{L}\p{N}][-/_]?$/u.test(text.slice(0, m.index)) || /^[-/_]?[\p{L}\p{N}]/u.test(text.slice(end));
      const amount = readMoney(m[0]);
      return !partOfMore && amount !== null && Math.abs(amount - value) < 0.005;
    })
    .map((m) => m.index + m[0].search(/\.?\d/));
}

/** "P.O. No:" and "PO" both become "po". */
const labelKey = (s: string) =>
  s
    .replace(new RegExp(`\\b(?:${CURRENCY})\\b|\\p{Sc}`, "gu"), " ")
    .toLowerCase()
    .replace(/(?<=\p{L})\.(?=\p{L}|\s|$|:)/gu, "")
    .replace(/[^\p{L}\p{N}%]+/gu, " ")
    .trim()
    .replace(/\s+(?:no|nr|num|number)$/, "");

/** The label that belongs to whatever starts at this position. */
function labelAt(source: string, at: number): string {
  const lineStart = source.lastIndexOf("\n", at - 1) + 1;
  const before = source.slice(lineStart, at);
  // A label starts after the last number, or after a gap between columns.
  const cut = [...before.matchAll(/[\p{L}\p{N}.,'/_-]*\p{N}\S*|\s{2,}|\t|\|/gu)].at(-1);
  const own = labelKey(cut ? before.slice(cut.index + cut[0].length) : before);
  if (own || (cut && /\S/.test(before))) return own;
  const above = source.slice(0, lineStart).split("\n").slice(0, -1).reverse();
  const line = above.find((l) => labelKey(l));
  return line && !/\p{N}/u.test(line) ? labelKey(line) : "";
}

const trimToken = (t: string) => t.replace(/^(?:[,'/_-]|\.(?!\d))+|[.,'/_-]+$/g, "");

/** Written after an amount in many countries, without being a code. */
const LOCAL_MONEY = /^(?:kr|z\u0142|rs|lei|ft|k\u010d|dh|tl|rm|rp)$/iu;
const MONEY_WORD = new RegExp(`^\\s?(?:(?:${CURRENCY})(?![\\p{L}])|(?:kr|z\\u0142|rs|lei|ft|k\\u010d|dh|tl|rm|rp)(?![\\p{L}]))`, "iu");

/** Another number later on the same line with no label of its own, as in "Total 100.00 20.00 120.00". */
function crowdedBy(source: string, at: number): string | null {
  const lineEnd = source.indexOf("\n", at);
  const rest = source.slice(at, lineEnd < 0 ? undefined : lineEnd);
  for (const m of [...rest.matchAll(TOKEN)].slice(1)) {
    const next = rest.slice(m.index + m[0].length);
    const own = labelAt(source, at + m.index);
    // "2 items" says what it counts. A number alone, or with a currency, doesn't.
    const counted = /^\s?\p{L}/u.test(next) && !MONEY_WORD.test(next);
    if ((own === "" || LOCAL_MONEY.test(own)) && !counted) return trimToken(m[0]);
  }
  return null;
}

/** Every value on the page that has one of these labels. */
function labelled(source: string, labels: string[]): string[] {
  const wanted = new Set(labels.map(labelKey));
  return [...source.matchAll(TOKEN)].filter((m) => wanted.has(labelAt(source, m.index))).map((m) => trimToken(m[0]));
}

export function missingPages(source: string): string | null {
  const groups = new Map<number, Set<number>>();
  for (const [, page, total] of source.matchAll(/\bpage\s+(\d{1,6})\s+of\s+(\d{1,6})\b/gi)) {
    groups.set(Number(total), (groups.get(Number(total)) ?? new Set()).add(Number(page)));
  }
  // Text can mention another document's pages, so trust the count that appears most.
  const [total, seen] = [...groups].sort((a, b) => b[1].size - a[1].size)[0] ?? [];
  if (!total || !seen) return null;
  if (total > 2000) return `the page count looks wrong (${total})`;
  const missing = Array.from({ length: total }, (_, i) => i + 1).filter((p) => !seen.has(p));
  if (!missing.length) return null;
  const more = missing.length > 5 ? ` and ${missing.length - 5} more` : "";
  return `missing page ${missing.slice(0, 5).join(", ")}${more} of ${total}`;
}

export type DayOrder = "day-first" | "month-first";
const SHORT_DATE = /(?<![\d/.-])(\d{1,2})([/.-])(\d{1,2})\2(\d{4})(?!\d)/g;
const MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"];

/** Works out the order from dates on the page that can only be read one way. */
export function dayOrder(source: string): DayOrder | null {
  const found = new Set<DayOrder>();
  for (const [, a, , b] of source.matchAll(SHORT_DATE)) {
    if (Number(a) > 12 && Number(b) <= 12) found.add("day-first");
    if (Number(b) > 12 && Number(a) <= 12) found.add("month-first");
  }
  return found.size === 1 ? ([...found][0] ?? null) : null;
}

/**
 * Turns 03/04/2026, 2026-04-03 or 3 April 2026 into an ISO date.
 * Returns null when it's unclear, impossible, or has a two-digit year.
 */
export function readDate(text: string, order: DayOrder | null): string | null {
  const iso = text.match(/(?<!\d)(\d{4})([/.-])(\d{1,2})\2(\d{1,2})(?!\d)/);
  const named = text.match(/(?<!\d)(\d{1,2})(?:st|nd|rd|th)?\s+(\p{L}{3,9})\.?,?\s+(\d{4})(?!\d)/u);
  const american = text.match(/(?<!\p{L})(\p{L}{3,9})\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})(?!\d)/u);
  const short = [...text.matchAll(SHORT_DATE)][0];
  const month = (name?: string) => MONTHS.indexOf((name ?? "").slice(0, 3).toLowerCase()) + 1;
  let y = 0, m = 0, d = 0;
  if (iso) [y, m, d] = [Number(iso[1]), Number(iso[3]), Number(iso[4])];
  else if (named && month(named[2])) [y, m, d] = [Number(named[3]), month(named[2]), Number(named[1])];
  else if (american && month(american[1])) [y, m, d] = [Number(american[3]), month(american[1]), Number(american[2])];
  else if (short) {
    const [a, b] = [Number(short[1]), Number(short[3])];
    const use = dayOrder(short[0]) ?? (a === b ? "day-first" : order);
    if (!use) return null;
    [y, m, d] = use === "day-first" ? [Number(short[4]), b, a] : [Number(short[4]), a, b];
  }
  if (y < 1900 || y > 2199) return null;
  const date = new Date(Date.UTC(y, m - 1, d));
  return date.getUTCMonth() === m - 1 && date.getUTCDate() === d ? date.toISOString().slice(0, 10) : null;
}

function checkField(field: Field, rule: FieldRule, source: string): string[] {
  const { value, quote } = field;
  if (value === null || value === undefined) {
    const seen = rule.labels ? labelled(source, rule.labels) : [];
    if (seen.length) return [`not returned, but the page shows ${seen[0]}`];
    return rule.critical ? ["not found"] : [];
  }
  if ((typeof value !== "string" && typeof value !== "number") || Number.isNaN(value)) return ["value isn't text or a number"];
  if (typeof value === "string" && !value.trim()) return ["empty text, should be null"];
  if (typeof quote !== "string" || !quote.trim()) return ["has a value but no quote"];
  const places = findWhole(source, quote);
  if (!places.length) return ["quote is not in the document"];

  const starts = places.flatMap((p) => findValue(value, source.slice(p.start, p.end)).map((i) => p.start + i));
  if (!starts.length) return ["value is not in its quote"];
  const reasons: string[] = [];
  if (rule.labels) {
    const wanted = new Set(rule.labels.map(labelKey));
    const prefixed = typeof value === "string" && rule.labels.some((l) => new RegExp(`^${escape(l)}[-_]?\\d`, "i").test(value));
    const beside = starts.filter((s) => wanted.has(labelAt(source, s)));
    if (!prefixed && !beside.length) {
      reasons.push(`no label beside it (looked for ${rule.labels.join(", ")})`);
    } else if (!rule.repeats) {
      const same = (t: string) =>
        typeof value === "number" ? Math.abs((readMoney(t) ?? NaN) - Math.abs(value)) < 0.005 : value.toLowerCase().includes(t.toLowerCase());
      const other = labelled(source, rule.labels).find((t) => !same(t));
      if (other) reasons.push(`the page also shows ${other} with that label`);
      const money = typeof value === "number" || /^[^\p{L}]*\d[\d.,']*[.,]\d{2}[^\p{L}\d]*$/u.test(value);
      const crowd = money ? beside.map((s) => crowdedBy(source, s)).find((t) => t !== null && !same(t)) : null;
      if (crowd) reasons.push(`${crowd} is on the same line with no label, so it isn't clear which amount this is`);
    }
  }
  return reasons;
}

const money = (v: unknown): number | null => (typeof v === "number" && Number.isFinite(v) ? v : typeof v === "string" ? readMoney(v) : null);

/** Checks every line of a table against the page, and what they add up to. */
function checkRows(rows: unknown[], rule: RowsRule, source: string): string[] {
  const reasons: string[] = [];
  const used = new Set<number>();
  let sum = 0;
  let whole = true;
  rows.forEach((item, i) => {
    const say = (reason: string) => reasons.push(`line ${i + 1}: ${reason}`);
    const row = (typeof item === "object" && item !== null && !Array.isArray(item) ? item : {}) as Record<string, unknown>;
    const amount = money(row[rule.amount]);
    if (amount === null) whole = false;
    else sum += amount;
    const quote = row.quote;
    if (typeof quote !== "string" || !quote.trim()) return say("has no quote");
    const places = findWhole(source, quote);
    if (!places.length) return say("its quote is not in the document");
    const place = places.find((p) => !used.has(p.start));
    if (!place) return say("another line already uses this part of the page");
    used.add(place.start);
    if (/\b(sub-?\s?total|total|(carried|brought) forward)\b/i.test(quote)) say("looks like a total and not an item");
    if (amount === null) return say("has no amount that can be read");
    if (!findValue(amount, quote).length) say("its amount is not in its quote");
    const [quantity, price] = [rule.quantity, rule.price].map((c) => (c ? money(row[c]) : null));
    if (quantity !== null && price !== null && Math.abs(quantity * price - amount) > 0.011) say(`${quantity} times ${price} isn't ${amount}`);
  });
  if (rule.total === null) reasons.push("there's no total to compare the lines with");
  else if (rule.total !== undefined && whole && Math.abs(sum - rule.total) > 0.011) {
    reasons.push(`the lines add up to ${sum.toFixed(2)}, and not ${rule.total.toFixed(2)}`);
  }
  return reasons;
}

export function verify(
  fields: Record<string, Field | Row[]>,
  source: string,
  rules: Record<string, FieldRule> = {},
): Result {
  const issues: Issue[] = [];
  const add = (field: string, reason: string) => issues.push({ field, reason });

  const pages = missingPages(source);
  if (pages) add("document", pages);
  if (typeof fields !== "object" || fields === null || Array.isArray(fields)) {
    add("document", "the output isn't a set of fields");
    return { status: "review", issues };
  }
  for (const name of new Set([...Object.keys(rules), ...Object.keys(fields)])) {
    const field = Object.hasOwn(fields, name) ? fields[name] : undefined;
    const rule = rules[name] ?? {};
    if (typeof field !== "object" || field === null) {
      add(name, "missing from the output");
      continue;
    }
    if (rule.rows || Array.isArray(field)) {
      if (!Array.isArray(field)) add(name, "should be a list of lines");
      else if (!rule.rows) add(name, "is a list, so its lines weren't checked. Add a rows rule");
      else checkRows(field, rule.rows, source).forEach((r) => add(name, r));
      continue;
    }
    if (!Object.hasOwn(field, "value")) {
      add(name, "has no value, not even null");
      continue;
    }
    const reasons = checkField(field, rule, source);
    reasons.forEach((r) => add(name, r));
    const own = !reasons.length && field.value !== null ? rule.check?.(field, source) : null;
    if (own) add(name, own);
  }
  return { status: issues.length ? "review" : "ok", issues };
}
