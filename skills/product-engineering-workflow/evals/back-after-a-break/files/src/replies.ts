export type Kind = "will pay" | "dispute" | "other";

/** Stand-in for the model that sorts reply emails. */
export function sortReply(text: string): Kind {
  if (/pay|transfer/i.test(text)) return "will pay";
  if (/wrong|unfair/i.test(text)) return "dispute";
  return "other";
}
