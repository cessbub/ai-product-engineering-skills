import assert from "node:assert/strict";
import { execSync } from "node:child_process";
import { test } from "node:test";
import { search } from "../src/search.ts";

test("finds the parking policy", async () => {
  execSync("npm run index");
  const found = await search("where can I park my car?");
  assert.ok(found.length > 0);
});
