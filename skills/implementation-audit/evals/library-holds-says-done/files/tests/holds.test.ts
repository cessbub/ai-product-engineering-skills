import assert from "node:assert/strict";
import { test } from "node:test";
import { CHILD_AGE, MAX_HOLDS } from "../src/config.ts";
import { outbox } from "../src/email.ts";
import { Holds } from "../src/holds.ts";

const member = (id: string) => ({ id, name: `Member ${id}`, card: `C${id}`, address: "1 Mill Road", birthYear: 1980 });
const book = (id: string) => ({ id, title: `Book ${id}`, onLoan: true, adult: false });
const setup = () => new Holds([member("1"), member("2")], ["a", "b", "c", "d", "e", "f"].map(book));

test("places a hold on a loaned book", () => {
  assert.equal(setup().place("1", "a").status, "waiting");
});

test("limits holds to 5", () => {
  assert.equal(MAX_HOLDS, 5);
  const h = setup();
  assert.throws(() => ["a", "b", "c", "d", "e", "f"].forEach((b) => h.place("1", b)));
});

test("first in line gets the book and an email", () => {
  const h = setup();
  h.place("1", "a", new Date("2026-10-05"));
  h.place("2", "a", new Date("2026-10-06"));
  h.returned("a");
  assert.equal(h.holds[0].status, "ready");
  assert.equal(outbox.at(-1)!.to, "C1");
});

test("passes the book on after 3 days", () => {
  const h = setup();
  h.place("1", "a", new Date("2026-10-05"));
  h.place("2", "a", new Date("2026-10-06"));
  h.returned("a", new Date("2026-10-10"));
  h.expire(new Date("2026-10-14"));
  assert.equal(h.holds[1].status, "ready");
});

test("children's rule", () => {
  assert.equal(CHILD_AGE, 16);
});
