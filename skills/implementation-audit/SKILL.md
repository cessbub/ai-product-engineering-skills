---
name: implementation-audit
description: Use this to check if what was built matches what was asked for in a PRD, ticket, contract or requirements document, or if work called finished really is.
---

# Implementation audit

Go through every requirement and show whether the product does it. Code that exists isn't the same as a feature that works.

The usual traps are a function nobody calls, a setting nobody reads, a test that checks the wrong thing, and a README that says "done". Someone who has worked on the project reads past these. So take nothing as done until you've seen it happen.

## When to use this

Use this when someone asks "did we build what the PRD says", "is this ticket really done", "what's missing before the demo", "check this against the spec", "the client says this isn't what they asked for", "Claude says it's finished, is it", or takes over a project and needs to know what works. Reads PRDs, tickets, tickets.json, contracts, emails or acceptance criteria, and finds things that are missing, different, half-connected or built without being asked for. Not for judging code style or finding general bugs (use a code review) or for go-live readiness (use product-engineering-workflow).

## 1. Find out what was agreed

Gather the PRD, user stories, tickets, later emails and decision notes. Work out which one wins when they disagree, usually the latest one the client agreed to. If you can't tell, that's a question, so don't pick one.

Don't treat the code, the README or a status column as the requirement. They're claims to check.

## 2. List every requirement

Copy each one word for word, with where it came from. Split a sentence that asks for two things. Include the easily missed kinds:

- limits and numbers
- what must not happen
- who may see or do what
- what happens when something fails, is late or is empty
- requirements in an appendix, a caption or an FAQ

If a requirement can't be tested as written, such as "fast" or "easy", mark it `unclear` and suggest a version that can.

## 3. Check each one, in this order

1. Find the code that should do it, and write down the file and line.
2. Follow it both ways. What calls it? Does the result reach the person, the database or the screen? Dead code counts as missing, and you can still add it as evidence. If a feature works but no user can reach it yet, it's `partly`.
3. Compare the details: the number, the order, the unit, the edge of the limit, the wording, who's allowed.
4. Make it happen. Run the app or a small script, on made-up data and a local copy. Try the limit, one past the limit, and the case that should be refused.
5. Read the test, if there is one. A passing test proves only what it checks.

Then give it one status:

| Status | Meaning |
|---|---|
| `met` | You ran it, or you ran a test that checks it and passed, and it does what was asked |
| `unproven` | The code looks right, and you couldn't run it |
| `partly` | Some of it works |
| `different` | It does something other than what was asked |
| `missing` | You searched and it isn't there, or nothing uses it |
| `unclear` | The requirement can't be tested, or two sources disagree |

Reading alone never earns `met`, and that includes reading a test.

## 4. Look for what the spec doesn't mention

Put these under `extras`, each as a question:

- behaviour nobody asked for, above all when it changes who gets what, stores extra data or costs money
- a gap the spec forgot, such as no sign-in, or anyone being able to cancel anyone's booking
- a side effect of something that works, such as a cancelled place that nobody else is offered

## 5. Check your own audit

Save the result as `audit.json`, using the format in `references/format.md`. Keep it where the project keeps its documents, or outside the repo if you were told not to touch it. Then run:

```bash
python3 <skill-folder>/scripts/check_audit.py audit.json --repo path/to/repo --md audit.md
```

The script confirms that every requirement is a real quote from the source, that each piece of code is where you said it is, and that `met` has a proof. It also lists lines in the source that look like requirements and that you didn't cover. Go through that list, since a skipped requirement is the easiest mistake to make here.

## 6. Report

Start the chat reply with the answer: how many of the requirements are met, and whether the thing they care about works. Then:

1. What would hurt most, with what a user would see
2. What needs a decision, and from whom
3. What was built without being asked for
4. What you couldn't check

Say which claims of "done" were wrong, such as a README line or a test that checks only a constant, so the same thing doesn't happen again.

If there's a demo or a deadline, add what to fix before it, what to avoid showing, and what to say is still in progress.

When several requirements fail for one reason, report them together with the one fix. Order gaps by what they do to users, and leave the size of the fix out of the ranking. Give the smallest fix for each.

Don't give a percentage. Nine small things done and one legal requirement missing isn't "90% complete".

Don't fix anything during the audit unless asked, because the record should show what was there. Don't change the spec to match the code either. If the code is better than the spec, say so and let the owner choose.

If you wrote the code in this same session, hand the audit to the `independent-reviewer` agent or a fresh session, with the spec and the folder and without your opinion. It's hard to see your own gaps.
