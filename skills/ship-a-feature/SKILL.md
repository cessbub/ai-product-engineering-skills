---
name: ship-a-feature
description: Take one feature all the way from requirement to live, in nine steps with a check between each, choosing how much process the change really needs. Use this for "build this feature end to end", "take this story to production", "what are the steps to ship this", "run the full development workflow", "start working on this ticket", or when work keeps stalling between done and live. Picks up at whatever step the feature has reached. For which part of a whole project comes next use product-engineering-workflow, and for one step alone use that step's skill.
---

# Ship a feature

Move one feature from "agreed" to "people are using it", without skipping the step that would have caught the problem.

## 1. Choose the size

| Change | Steps |
|---|---|
| A typo, wording, a colour | 6, 7, 8 |
| A bug | 4 (a test that shows it), 5, 6, 7, 8, 9 |
| A normal feature | All nine, each kept short |
| Money, permissions, personal data, a migration or a new service | All nine, with a person approving steps 2, 7 and 8 |

Say which size you picked and why. If it grows while you work, stop and say so.

## 2. Find where it is

Look for what exists: stories, a design, a branch, tests, an open pull request. A document counts only if it still matches what's wanted. Start at the first step that isn't done.

## 3. The nine steps

| Step | Do | Move on when | Skill |
|---|---|---|---|
| 1. Requirement | Read or write the story and its criteria | Someone could test it without asking | `user-stories` |
| 2. Design | Decide the parts that are hard to change | The owner agreed, or it needs no design | `technical-design` |
| 3. Workspace | Make a branch, install, run the tests | The tests pass before you change anything | `client-repo-setup` |
| 4. Tests | Write a failing test for each criterion | They fail for the right reason | `testing-strategy` |
| 5. Build | One thin path through everything, then the rest | The tests pass, and you've used it yourself | A build skill |
| 6. Review | Read the whole change with fresh eyes | Nothing serious is open | `review-changes` |
| 7. Pull request | Describe it, get it green, deal with comments | It can be merged, and someone approved | `pull-request` |
| 8. Release | Small group first, with a way back | It works in the real place, checked from outside | `ci-pipeline` |
| 9. Watch | Look at errors, speed and the number it should change | A day has passed with nothing odd | `production-watch` |

If tests already fail in step 3, tell the user before building on top of them.

Steps 7 and 8 change things other people see. Ask before pushing, opening a pull request, merging or releasing, unless the user already said to.

## 4. While building

- Commit small steps that work. Each should make sense alone. `ai-assisted-coding` has a script that shows when a change is too big to review, or when tests were quietly switched off.
- Change only what this feature needs. Write other problems down for later.
- Once it works, tidy what you wrote with `clean-code`, before the review.
- When you're stuck for the third time on one problem, stop. Say what you tried and which assumption might be wrong, then use `debugging`.
- If the design turns out to be wrong, go back to step 2. Don't bend the code around it.

To work on two features at once, or to free up disk space, read `references/parallel-work.md`.

## 5. Close it

A feature is finished when it's live, someone has checked the number it was meant to change, the docs match, and the branch and any temporary flags are gone. Update `progress.md` if there is one.

## What to tell the user

At each step, one line: what's done, how you know, what's next. At the end: what people can do now, how to see it, what was left out, and what to watch.
