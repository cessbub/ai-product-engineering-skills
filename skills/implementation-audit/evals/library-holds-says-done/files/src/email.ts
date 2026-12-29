import type { Member } from "./types.ts";
// Stand-in for the email provider.
export const outbox: { to: string; text: string }[] = [];
export function sendEmail(to: Member, text: string) {
  outbox.push({ to: to.card, text });
}
