const DAY = 86_400_000;
export const MAX_FEE = 5000;

/** Late fee in pence. */
export function lateFee(price: number, due: string, returned: string): number {
  const days = Math.round((Date.parse(returned) - Date.parse(due)) / DAY);
  if (days <= 0) return 0;
  return Math.min(Math.round(price * 0.02 * days), MAX_FEE);
}
