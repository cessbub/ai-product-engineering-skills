// Stand-in for the LLM call, so the project runs offline.
// It behaves the way the real one did in testing: asked for a field, it gives one.
export type ModelReply = { text: string; inputTokens: number; outputTokens: number };

export async function callModel(prompt: string): Promise<ModelReply> {
  const doc = prompt.split("INVOICE:")[1] ?? "";
  const find = (re: RegExp) => doc.match(re)?.[1]?.trim();
  const number = find(/Invoice\s+(?:no\.?\s*)?([A-Z0-9-]+)/i) ?? "0";
  const date = find(/Date:\s*(\S+)/i) ?? "01/01/2026";
  const [a, b, y] = date.split("/");
  const reply = {
    invoice_date: `${y}-${a.padStart(2, "0")}-${b.padStart(2, "0")}`,
    po_number: find(/PO:\s*(\S+)/i) ?? `PO-${number}`,
    total: Number((find(/Total[^\d]*([\d.,]+)/i) ?? "0").replace(/,/g, "")),
  };
  return { text: JSON.stringify(reply), inputTokens: Math.ceil(prompt.length / 4), outputTokens: 60 };
}
