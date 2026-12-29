---
name: clean-code
description: Use this to refactor, tidy or simplify code without changing what it does, when a function is too long or messy, or when someone asks about SOLID, KISS, DRY or YAGNI.
---

# Clean code

Leave code that the next person can change without fear, and that does exactly what it did before.

Code gets read far more often than it gets written. What matters is how quickly someone can find the right place, understand it and change it. Short functions and tidy names help with that. They aren't the goal.

## When to use this

Use this for "clean up this code", "refactor this", "make this readable", "this function is too long", "is this clean code", "does this follow SOLID", "KISS, DRY or YAGNI", "separation of concerns", "Claude's code is messy", or after a prototype works and before others build on it. For finding bugs in a change use review-changes, and for understanding code you own use teach-me-the-code.

## 1. Choose the job

| They want | Do |
|---|---|
| An opinion | Steps 2 and 4, then report. Change nothing. |
| A clean-up | All the steps |
| To understand a principle | Explain it with their own code, before and after |
| New code | Write it the way step 4 describes, in the project's style |

Clean the part they named, or what they're about to change. Don't tidy the whole repo along the way, because it hides the real change from whoever reviews it.

## 2. Read before judging

- Read `CLAUDE.md` and two or three neighbouring files. The project's own style beats anything here.
- Find out who calls the code. A function that looks unused might be called by name from somewhere else.
- Look for the reason behind anything ugly. Check the history and the tests, since a strange line is often a fixed bug.

## 3. Make it safe

Run the tests. If none cover this code, write a few that record what it does now, odd cases included. If it does something wrong, keep that behaviour, tell the user, and fix it separately.

If you can't test it, keep to changes a tool can do for you, such as renaming, and say so.

## 4. What to look for

Take them in this order. The top ones confuse people most.

| Look for | Do | Leave it when |
|---|---|---|
| A name that misleads or says nothing, such as `data`, `handle`, `tmp2` | Say what it holds or does, with units: `timeoutSeconds`. Use one word for one idea everywhere. | It's `i` in a three-line loop |
| A function doing several jobs | Split it where you'd write "and then". Keep each one at one level: either the steps or the details. | The pieces make sense only together |
| Deep nesting | Deal with the odd cases first and return early | |
| `true` or `null` as an argument that switches behaviour | Make two functions, or name the options | |
| A function that answers a question and also changes something | Separate them, or make the name say both | It has to happen in one step, such as taking the next job from a queue |
| The same rule in two places | Put it in one place | They only look alike and will change for different reasons |
| A number or text with a hidden meaning | Name it, with the reason | |
| An error that's caught and ignored | Handle it, add what was being attempted, or let it through | |
| "Nothing" that callers forget to check | Return an empty list, or a type that makes them check | "Not found" and "failed" have to stay different |
| A class or file with many reasons to change | Separate them by who asks for the change | It's long and about one thing |
| Another company's library used all over | Wrap it in one place, in your own words | It's used once |
| A comment that repeats the code, or old code commented out | Delete it. Git remembers. | The comment gives a reason, a warning or a link |

`references/examples.md` shows some of these before and after, in TypeScript and Python. `references/principles.md` explains SOLID, KISS, DRY, YAGNI and separation of concerns, with the signs that you've lost each one and when to leave it alone. Read it when the user names one.

## 5. Change it in small steps

One kind of change at a time: rename, run the tests, commit if the user wants commits. Then split, and run them again. If something breaks, go back to the last green step.

Never mix a clean-up with a change in behaviour. If you find a bug, write it down and carry on.

Stop when the next step would only move code around.

## 6. Check that it's better

- The tests pass, and you didn't edit them to make that happen.
- Nothing others rely on has changed: public names, saved data, API fields, error codes, log lines someone searches for.
- It isn't slower where speed matters. Watch for a database call that moved inside a loop.
- Someone new could find where to make the most likely next change. If they now have to open six files to follow one action, put some of it back.

## Where the usual advice goes too far

| Advice | Where it stops helping |
|---|---|
| Tiny functions everywhere | Ten functions of three lines, each called once, can be harder to follow than one of thirty. Split where a name adds something. |
| Never repeat yourself | Two similar pieces are fine. Joining them too early gives you one function with five options. Wait for the third, unless it's a business rule, which belongs in one place from the start. |
| An interface for everything | Add one when there's a second version, or when a test needs it. |
| No comments at all | Code shows what happens. It can't show why the supplier's API needs a two-second wait. |
| Exceptions for everything | Go, Rust and plenty of TypeScript return errors as values. Follow the language and the project. |

## Code that calls a model

- Keep prompts in their own files with a version, away from the code that sends them.
- Put the call to the model in one place, with the timeout, retries and cost log.
- Turn the answer into a checked type as soon as it arrives. The rest of the code shouldn't know that it came from a model.
- Keep business rules in code and out of the prompt, so they can be tested.

## What to tell the user

What's easier now, in one line, with the most useful before and after. Then what you left alone and why, any bug you found and didn't fix, and the test result. For a review, give at most five things, the most confusing first. If the code is fine, say so and change nothing.

The well-known source for many of these ideas is *Clean Code* by Robert C. Martin (2008). Read it for the full argument. This page is a shorter, separate take on it.
