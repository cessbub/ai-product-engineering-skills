export type Member = { id: string; name: string; card: string; address: string; birthYear: number; donor?: boolean };
export type Book = { id: string; title: string; onLoan: boolean; adult: boolean };
export type Hold = { id: number; bookId: string; memberId: string; placedAt: Date; status: "waiting" | "ready" | "cancelled" | "collected"; readyAt?: Date };
