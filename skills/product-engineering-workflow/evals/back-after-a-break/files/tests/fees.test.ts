import assert from "node:assert/strict";
import { test } from "node:test";
import { lateFee } from "../src/fees.ts";

test("two percent a day", () => assert.equal(lateFee(10000, "2026-12-01", "2026-12-04"), 600));
test("nothing when it's on time", () => assert.equal(lateFee(10000, "2026-12-01", "2026-12-01"), 0));
test("stops at the maximum", () => assert.equal(lateFee(90000, "2026-12-01", "2026-12-31"), 5000));
