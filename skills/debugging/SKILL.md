---
name: debugging
description: Use this for any error, crash, bug, failing or flaky test, or slow page or query whose cause isn't known yet. Also when someone is stuck or wants a rubber duck.
---

# Debugging

Find the cause before you change anything.

Guessing feels quick. Each guess leaves a change behind, and after five of them there are two bugs and nobody knows which edit did what. If you can't say why a fix works, you haven't found it.

## When to use this

Use this for "debug this", "why is this failing", "fix this bug", "this test fails sometimes", "it works on my machine", "it worked yesterday", "I've been stuck on this for hours", "why is this page slow", "is this an N+1 query", "rubber duck this with me", "you keep trying the same thing", or any error, crash or wrong result with an unknown cause. If people are being harmed in a live product right now start with incident-response, and for wrong answers from an AI model use llm-error-analysis.

## 1. See it happen

- Read the whole error, starting with the first one. Later errors are usually caused by it. Open the file and line it names.
- Make it happen again, and write down the exact steps. Then find the smallest version that still fails.
- Write one line each: what should happen, what happens, when it started, who it happens to.

If you can't make it happen, don't fix it yet. Add a log line where it would show, and compare the times it fails with the times it doesn't: data, user, time of day, version.

## 2. Look at what's true

Print the real value, at the real place. Most long hunts end at something everyone was sure of.

Check these early, because they're quick:

- Is the code that's running the code you're reading? Old build, wrong branch, wrong folder, cached page.
- Are the settings what you think, in this environment?
- Is it your code, or the data?

## 3. Narrow it down

| You have | Do |
|---|---|
| It worked before | Look at what changed. `git bisect` finds the commit by halving. |
| It works somewhere else | List every difference, small ones too, and remove them one at a time |
| Several steps in a row | Check the value halfway. Then you know which half is wrong. Repeat. |
| One bad input among many | Halve the input until the smallest part still fails |
| Similar code that works | Read both side by side |

Follow a bad value backwards to where it was made. The line that crashes is often innocent.

If the problem is speed, read `references/slow.md`. It covers finding where the time goes, N+1 queries, reading a query plan, and slow model calls.

## 4. Test one explanation

Write it down: "I think [cause], because [evidence]. If so, [this check] will show [this]."

Then do the check, and nothing else. If it's wrong, undo what you changed for it, and write down what you ruled out. Changing two things at once tells you nothing, even when it works.

An explanation has to fit all the facts, including why it doesn't happen every time.

## 5. Fix the cause

1. Write a test that fails because of this bug. Run it and see it fail.
2. Make the smallest change at the place where it goes wrong. A check where it shows up only hides it.
3. Run the new test, then all of them.
4. Go through the original steps again, by hand.
5. Take out your extra logging.

The test stays for good. That's regression testing: once a bug is fixed, a computer checks every day that it's still fixed. Name the test after what's true, such as "a refund can't be more than the payment", and mention the bug it came from.

Then look for its brothers. The same mistake is often in two or three other places. Report those before changing them.

## 6. When you're stuck

After three explanations have failed, stop. More tries at the same speed won't help.

- Rubber duck it. Explain the code aloud, line by line, to anything that will listen, saying what each line does and how you know. The bug is often where you say "obviously".
- List what you've assumed and never checked. Check the most boring one.
- Start fresh with only the facts: the steps, the evidence, what's ruled out. Leave out your theories. This works for people and for AI agents, whose earlier wrong guesses are still in the conversation.
- Ask if the design is the problem. When each fix breaks something else, it usually is.
- Take a break. It isn't a joke.

If the user wants to be asked and not told, play the duck: ask what they expect at each line, and let them find it.

## Bugs that come and go

| Usual cause | Sign | Settle it |
|---|---|---|
| Timing, or two things at once | Fails more on a busy or slow machine | Add a delay on purpose at the suspicious place |
| Tests sharing data | Passes alone, fails with the others | Run it alone, then in a different order |
| Dates and time zones | Fails at night, or at the end of the month | Fix the clock in the test |
| Order that isn't promised | A list comes back in another order | Sort it, or stop relying on it |
| Something outside | Fails in groups | Look at its status and reply times |

First find out how often it fails. Then, after the fix, run it about 3 times as many runs as it takes to fail once: if it failed 1 time in 50, that's 150 runs. With only 50, an unfixed bug still passes them all about 1 time in 3. "It passed once" means nothing here. Don't add a retry or a longer wait to hide it, unless you know the cause and say so.

## When AI wrote the code

Look here first: a function or option that doesn't exist in the installed version, an error that's caught and ignored, a fallback that returns pretend data, a test that was changed to match the bug, two versions of the same function, and a comment that describes something the code doesn't do.

## What to tell the user

The cause in one sentence, with the evidence. What you changed, and the test that would catch it now. What you ruled out, if they'd wonder. Then other places with the same problem. If you haven't found it, say so, with what's ruled out and the next check. Don't call it fixed until the original steps work.
