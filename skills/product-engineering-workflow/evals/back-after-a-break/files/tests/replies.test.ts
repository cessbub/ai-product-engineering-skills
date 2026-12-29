import assert from "node:assert/strict";
import { test } from "node:test";
import { sortReply } from "../src/replies.ts";

test("a promise to pay", () => assert.equal(sortReply("I'll transfer it on Friday"), "will pay"));
test("a refusal that mentions paying", () => assert.equal(sortReply("I won't pay, this is wrong"), "dispute"));
