/**
 * Checks extracted fields against the text they came from.
 * No dependencies. Copy this file and its test into your project, then add your own rules.
 */

export type Field = { value: string | number | null; quote: string | null };

export type FieldRule = {
  /** A null in this field sends the document to a person. */
  critical?: boolean;
  /** One of these must be on the quoted line, or alone on the line above it. */
  labels?: string[];
  /** None of these may be there, such as "excl. VAT" for a total or "PO Box" for a PO number. */
  notLabels?: string[];
  /**
   * Set this when the value was rewritten and can't match the page, such as an ISO date.
   * It turns off the value-in-quote test, so it needs a `check` that does the comparison.
   */
  rewritten?: boolean;
  /** Your own test, run on top of the others. Return a reason, or null when the field is fine. */
  check?: (field: Field, source: string) => string | null;
};

export type Issue = { field: string; reason: string };
export type Result = { status: "ok" | "review"; issues: Issue[] };

const tidy = (s: string) => s.toLowerCase().replace(/\s+/g, " ").trim();

/** Finds whole words and whole numbers only, so 55 isn't found inside 5512, or 31 inside 310.00. */
function hasWhole(text: string, part: string): boolean {
  const escaped = tidy(part).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  if (!escaped) return false;
  return new RegExp(`(?<![\\p{L}\\p{N}]|\\p{N}[.,])${escaped}(?![\\p{L}\\p{N}]|[.,]\\p{N})`, "u").test(tidy(text));
}

// A number with its sign and currency: 1,200.00, -100, (45.50), GBP -100, \u00a3-100.
const NUMBER = /(?:(?<!\w)[-\u2212(]\s*)?(?:(?:\b[A-Z]{3}\s+|\p{Sc}\s*)[-\u2212(]?)?\d[\d.,]*/gu;
const isNegative = (n: string) => /^\D*[-\u2212(]/.test(n);

/** Reads 1,200.50, 1.200,50 and -100.00. Returns null when unclear, such as 1.200. */
export function readAmount(text: string): number | null {
  const m = text.match(NUMBER)?.[0];
  if (!m) return null;
  const raw = m.replace(/^[^\d]+/, "").replace(/[.,]+$/, "");
  const decimal = raw.match(/[.,](\d{1,2})$/);
  const whole = decimal ? raw.slice(0, -decimal[0].length) : raw;
  if (!decimal && (whole.match(/[.,]/g) ?? []).length === 1) return null;
  if (!/^\d+$|^\d{1,3}([.,]\d{3})+$/.test(whole)) return null;
  const amount = Number(whole.replace(/[.,]/g, "") + (decimal ? `.${decimal[1]}` : ""));
  return isNegative(m) ? -amount : amount;
}

function valueInQuote(value: string | number, quote: string): boolean {
  if (typeof value === "string") return hasWhole(quote, value);
  return (quote.match(NUMBER) ?? []).some((n) => {
    // An unclear number, such as 1,200, is read as thousands. Money has no three-digit decimals.
    const read = readAmount(n) ?? Number(n.replace(/[^\d]/g, "")) * (isNegative(n) ? -1 : 1);
    return Math.abs(read - value) < 0.005;
  });
}

/** Every place the quote appears, as the text a label could be in. */
function labelText(field: Field, source: string): string[] {
  const quote = field.quote ?? "";
  if (quote.includes("\n")) return [quote];
  const lines = source.split("\n");
  return lines.flatMap((line, i) => {
    if (!hasWhole(line, quote)) return [];
    // The line above is a label only if this line has no words of its own apart from a currency
    // code, and the line above has no number of its own.
    const value = String(field.value);
    const rest = (typeof field.value === "string" ? line.replace(value, "") : line.replace(/\d[\d.,]*/g, ""))
      .replace(/\b[A-Z]{3}\b/g, "");
    const above = lines[i - 1] ?? "";
    return [/\p{L}/u.test(rest) || /\d/.test(above) ? line : `${above}\n${line}`];
  });
}

export function missingPages(source: string): string | null {
  const marks = [...source.matchAll(/page\s+(\d+)\s+of\s+(\d+)/gi)];
  if (marks.length === 0) return null;
  const total = Math.max(...marks.map((m) => Number(m[2])));
  const seen = new Set(marks.map((m) => Number(m[1])));
  const missing = Array.from({ length: total }, (_, i) => i + 1).filter((p) => !seen.has(p));
  return missing.length ? `missing page ${missing.join(", ")} of ${total}` : null;
}

export type DayOrder = "day-first" | "month-first";
const SLASH_DATE = /(?<!\d)(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})(?!\d)/g;

/** Works out the order from dates on the page that can only be read one way. */
export function dayOrder(source: string): DayOrder | null {
  const found = new Set<DayOrder>();
  for (const [, a, b] of source.matchAll(SLASH_DATE)) {
    if (Number(a) > 12 && Number(b) <= 12) found.add("day-first");
    if (Number(b) > 12 && Number(a) <= 12) found.add("month-first");
  }
  return found.size === 1 ? [...found][0] : null;
}

/** Turns 03/04/2026 or 2026-04-03 into an ISO date. Returns null when it's unclear or impossible. */
export function readDate(text: string, order: DayOrder | null): string | null {
  const iso = text.match(/(?<!\d)(\d{4})-(\d{2})-(\d{2})(?!\d)/);
  let year: number, month: number, day: number;
  if (iso) {
    [year, month, day] = [Number(iso[1]), Number(iso[2]), Number(iso[3])];
  } else {
    const m = [...text.matchAll(SLASH_DATE)][0];
    if (!m) return null;
    const [a, b] = [Number(m[1]), Number(m[2])];
    const use = dayOrder(m[0]) ?? (a === b ? "day-first" : order);
    if (!use) return null;
    year = Number(m[3]);
    [day, month] = use === "day-first" ? [a, b] : [b, a];
  }
  const date = new Date(Date.UTC(year, month - 1, day));
  if (date.getUTCMonth() !== month - 1 || date.getUTCDate() !== day) return null;
  return date.toISOString().slice(0, 10);
}

export function verify(
  fields: Record<string, Field>,
  source: string,
  rules: Record<string, FieldRule> = {},
): Result {
  const issues: Issue[] = [];
  const add = (field: string, reason: string) => issues.push({ field, reason });

  const pages = missingPages(source);
  if (pages) add("document", pages);

  for (const name of new Set([...Object.keys(rules), ...Object.keys(fields)])) {
    const field = fields[name];
    const rule = rules[name] ?? {};
    if (rule.rewritten && !rule.check) throw new Error(`${name}: a rewritten field needs a check`);
    if (!field) {
      add(name, "missing from the output");
      continue;
    }
    if (field.value === null) {
      if (rule.critical) add(name, "not found");
      continue;
    }
    if (typeof field.value === "string" && !field.value.trim()) {
      add(name, "empty text, should be null");
      continue;
    }
    if (!field.quote?.trim()) {
      add(name, "has a value but no quote");
      continue;
    }
    if (!hasWhole(source, field.quote)) {
      add(name, "quote is not in the document");
      continue;
    }
    if (!rule.rewritten && !valueInQuote(field.value, field.quote)) add(name, "value is not in its quote");
    if (rule.labels || rule.notLabels) {
      const places = labelText(field, source);
      const { labels, notLabels } = rule;
      const wrong = notLabels?.find((l) => places.some((p) => hasWhole(p, l)));
      if (labels && !places.some((p) => labels.some((l) => hasWhole(p, l)))) {
        add(name, `no label beside it (looked for ${labels.join(", ")})`);
      }
      if (wrong) add(name, `wrong label beside it (${wrong})`);
    }
    const reason = rule.check?.(field, source);
    if (reason) add(name, reason);
  }
  return { status: issues.length ? "review" : "ok", issues };
}
