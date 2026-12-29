// Stand-ins for the two models, so the project runs offline.
export const EMBEDDING_MODEL = "small-embed-2";

const stem = (w: string) => w.replace(/(ing|ed|es|s)$/, "");

/** Turns text into a vector from its words. A real model would also catch meaning. */
export async function embed(text: string): Promise<number[]> {
  const v = new Array(256).fill(0);
  for (const w of text.toLowerCase().match(/[a-z0-9]+/g) ?? []) {
    if (w.length < 3) continue;
    let h = 7;
    for (const c of stem(w)) h = (h * 31 + c.charCodeAt(0)) % 256;
    v[h] += 1;
  }
  const size = Math.hypot(...v) || 1;
  return v.map((x) => x / size);
}

/** Answers with the first passage. With no passages, it makes something up, as a real model can. */
export async function complete(prompt: string): Promise<string> {
  const passages = prompt.split("PASSAGES:")[1]?.split("QUESTION:")[0]?.trim();
  return passages ? passages.split("\n---\n")[0] : "Most companies offer about 10 days, so you should be fine.";
}
