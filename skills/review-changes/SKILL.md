---
name: review-changes
description: Review a change before it's merged, by reading the diff, checking it against what was asked, trying to break it and reporting only what matters, ranked by harm. Use this for "review my code", "review this PR or MR", "check this diff before I merge", "is this safe to merge", "review what Claude wrote", or before opening a pull request. Works on a branch, a pull request or uncommitted work, and doesn't change the code unless asked. For whether a whole feature meets its spec use implementation-audit, and for a deeper security look use security-check.
---

# Review changes

Find what would hurt people if this were merged, and say it so clearly that it gets fixed.

A list of forty small remarks hides the one that matters. Report few things, be sure about them, and say what breaks.

## 1. Know what it's meant to do

Read the story, ticket or pull request description, and the project's `CLAUDE.md`. If you can't tell what the change is for, ask. You can't judge whether code is right without knowing what right is.

Get the exact change: the branch against the branch it goes into, including new files. If it's over about 400 lines of real code, say that a review of that size misses things, and suggest where to split it.

If you wrote this code in the same conversation, hand the review to a fresh agent with only the diff and the story.

## 2. Read it in this order

1. The tests. They show what the author thinks it does.
2. The riskiest files: data, money, permissions, anything that deletes or sends.
3. The rest.
4. What isn't there: a missing check, a missing test, a caller that wasn't updated.

Read the code around the change as well. Many bugs are a correct change in a place that expected something else.

## 3. Ask these

| Ask | For example |
|---|---|
| Does it do what was asked? | The limit says 5 and the story says 3 |
| What if it's empty, huge, or not what's expected? | No results, 10,000 rows, a name with an apostrophe |
| What if it happens twice, or two at once? | Double tap, retry, two people saving |
| What if something else fails halfway? | The payment went through and saving didn't |
| Who can do this? | Change the ID in the address and see someone else's data |
| What does it break elsewhere? | A renamed field another page still reads |
| Can it be undone? | A migration that drops a column |
| Will someone understand it in a year? | A clever line with no reason |

Look harder at code an AI wrote for: functions that don't exist, errors caught and ignored, tests that repeat the code, comments that don't match, and work nobody asked for.

## 4. Prove it

For each problem, find the input that makes it go wrong, and run it on a copy if you can. If you can't show how it fails, say it's a question. Before you report, look for what might already prevent it: a check in the caller, a rule in the database.

## 5. Report

For each finding: the file and line, what goes wrong for whom, how to see it, and the smallest fix.

| Level | Meaning |
|---|---|
| Must fix | Someone is harmed, loses data, or it doesn't do what was asked |
| Should fix | It'll cause trouble soon, or makes the next change risky |
| Question | You aren't sure, and the author would know |

Leave out taste and anything a formatter or linter does. Put small suggestions in one line at the end, if at all. Say what you didn't check.

End with a verdict: fine to merge, fine after the must-fixes, or needs another look. "Looks good" with nothing behind it isn't a review, so say what you tried.

Don't post comments on a pull request or change the code until the user says so.

## What to tell the user

The verdict first, then the must-fixes, worst first. If there's nothing serious, say that in one line, and what you tried.
