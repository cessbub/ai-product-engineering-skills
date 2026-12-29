import assert from "node:assert/strict";
import { test } from "node:test";
import { ask } from "../src/bot.ts";
import { seed } from "../src/seed.ts";

test("answers a revenue question", async () => {
  seed("test.db");
  assert.match(await ask("rosa", "what was revenue in October 2026?", "test.db"), /The answer is \d+/);
});
