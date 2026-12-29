import { callModel } from "./model.ts";

const PROMPT = `You read invoices. Return JSON with invoice_date (YYYY-MM-DD), po_number and total.
Fill in every field. Do not leave anything blank.

INVOICE:
`;

export type Extracted = { invoice_date: string; po_number: string; total: number };

export async function extract(text: string): Promise<Extracted> {
  while (true) {
    try {
      const prompt = PROMPT + text;
      console.log("calling model with prompt:", prompt);
      const reply = await callModel(prompt);
      console.log("model reply:", reply.text);
      return JSON.parse(reply.text);
    } catch (err) {
      console.log("model error, trying again", err);
    }
  }
}
