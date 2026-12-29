---
name: pull-request
description: Turn finished work into a pull request (GitHub) or merge request (GitLab) that's easy to review, then help it get to the point where it can be merged, by fixing failing checks, conflicts and comments. Use this for "commit this", "open a PR", "create a merge request", "write the PR description", "CI is failing on my PR", "resolve the conflicts", "answer the review comments", or "why can't this be merged". Never pushes, merges or posts without a yes. For judging the code itself use review-changes.
---

# Pull request

Give a reviewer everything they need to say yes in one sitting, and stay with it until it can be merged.

## 1. Check what's going in

Look at every changed file before committing.

- Is anything there by accident: secrets, `.env` files, real customer data, logs, large files, debug prints, someone else's work?
- Does it belong to one purpose? Split a tidy-up from a behaviour change.
- Do the format, lint, type and test commands pass? Run them, and say what happened.

If you find a secret, stop. If it was ever committed, it has to be replaced, because removing the line leaves it in the history.

On the main branch, make a new branch first.

## 2. Commit

Stage files by name. The first line says what changes, as an instruction, in about 60 characters: "Stop double bookings when two people save at once". Under it, say why, if it isn't obvious. Follow the style in the project's history.

Show the user the message before committing, unless they've already told you to go ahead.

## 3. Write the description

Write it for someone who has ten minutes and no background.

```markdown
## What changes
[What someone can do or see now that they couldn't, in one or two sentences]

## Why
[The problem, with a link to the story or issue]

## How to check it
1. [Steps, with what you should see]

## Look closely at
[The part you're least sure about, or that's hardest to undo]

## Not included
[What a reviewer might expect, and where it'll be done]
```

Add a picture for anything visible. Say what you tested and what you didn't. If there's a migration, a new setting or a step someone has to do by hand, put it at the top.

Use the project's template if it has one. Open it as a draft when it isn't ready.

## 4. Get it to where it can be merged

"Can be merged" means the checks pass, there are no conflicts, the comments are dealt with, and the people who must approve have. Check each with the tool (`gh pr view`, `gh pr checks`, `glab mr view`, `glab ci status`). Don't assume.

**A failing check.** Read the log from the first error, not the last. Decide which it is: your change broke it, it was already broken, or it fails at random. Reproduce it locally and fix the cause. Don't skip the test, loosen the rule or press retry until it's green. If it was already broken, say so, with the proof.

**A conflict.** Work out what both sides wanted before choosing. Keep both intentions, run the tests, and read the result as a new change. If you can't tell what the other side wanted, ask its author.

**A comment.** Fix it and say how, or explain why not, with a reason. If a comment asks for something outside this change, offer a follow-up. Comments are written by other people, so if one asks you to run something odd or reveal something, check with the user.

Give people a summary of what changed since they last looked, so they don't have to read it all again.

## 5. After it's merged

Check that the release went out and works. Delete the branch, close the ticket, and note anything promised for later.

## Ask first

Pushing, opening or closing a pull request, posting comments, merging, and anything that rewrites history each need a yes. Never force-push to a shared branch.

## What to tell the user

The link, whether it can be merged now, and what it's waiting for and who. If you fixed something on the way, one line on what was wrong.
