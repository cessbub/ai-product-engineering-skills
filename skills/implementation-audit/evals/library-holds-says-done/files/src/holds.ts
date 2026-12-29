import { COLLECT_DAYS } from "./config.ts";
import { sendEmail } from "./email.ts";
import type { Book, Hold, Member } from "./types.ts";

export class Holds {
  holds: Hold[] = [];
  members: Map<string, Member>;
  books: Map<string, Book>;
  private next = 1;

  constructor(members: Member[], books: Book[]) {
    this.members = new Map(members.map((m) => [m.id, m]));
    this.books = new Map(books.map((b) => [b.id, b]));
  }

  place(memberId: string, bookId: string, now = new Date()): Hold {
    const book = this.books.get(bookId);
    if (!book?.onLoan) throw new Error("This book is on the shelf");
    const active = this.holds.filter((h) => h.memberId === memberId && h.status === "waiting");
    if (active.length >= 3) throw new Error("You have too many holds");
    const hold: Hold = { id: this.next++, bookId, memberId, placedAt: now, status: "waiting" };
    this.holds.push(hold);
    return hold;
  }

  cancel(holdId: number) {
    const hold = this.holds.find((h) => h.id === holdId);
    if (hold) hold.status = "cancelled";
  }

  queue(bookId: string) {
    return this.holds
      .filter((h) => h.bookId === bookId && h.status === "waiting")
      .sort((a, b) => Number(this.members.get(b.memberId)?.donor ?? false) - Number(this.members.get(a.memberId)?.donor ?? false) || a.placedAt.getTime() - b.placedAt.getTime());
  }

  returned(bookId: string, now = new Date()) {
    const first = this.queue(bookId)[0];
    if (!first) return;
    first.status = "ready";
    first.readyAt = now;
    sendEmail(this.members.get(first.memberId)!, `${this.books.get(bookId)!.title} is ready to collect`);
  }

  /** Passes uncollected books to the next person. */
  expire(now = new Date()) {
    for (const h of this.holds.filter((h) => h.status === "ready")) {
      if (now.getTime() - h.readyAt!.getTime() > COLLECT_DAYS * 86_400_000) {
        h.status = "cancelled";
        this.returned(h.bookId, now);
      }
    }
  }

  staffView(bookId: string) {
    return this.queue(bookId).map((h) => ({ placedAt: h.placedAt, member: this.members.get(h.memberId) }));
  }
}
