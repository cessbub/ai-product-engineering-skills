---
name: prd-writer
description: Write, rewrite or review a PRD (product requirements document) that a designer, an engineer and an AI agent can all build from, with every requirement checkable and traced to where it came from. Use this for "write a PRD", "turn this idea into requirements", "spec this feature", "review my PRD", "what's missing from this spec", "challenge this PRD", "should we build this at all", or when building is about to start from a chat, a call or a one-line idea. Covers the extra decisions AI features need, such as what a wrong answer costs and what happens when the model doesn't know. For tickets from one call use client-call-to-tickets, and for stories from an agreed PRD use user-stories.
---

# PRD writer

Write down what's being built, for whom and how anyone will know it worked, in a document people will finish reading.

A PRD goes wrong in two ways. It says things nobody decided, because an AI filled the gaps nicely. Or it buries the five decisions that matter under twenty paragraphs that don't. So keep it short, show where each requirement came from, and leave a visible hole where nobody has decided yet.

## Pick the job

| The user has | Do this |
|---|---|
| An idea, notes or a call | Write a new one. Start at step 1. |
| An old or messy PRD | Rewrite it. Keep every decision, move the rest, and list what you dropped. |
| A finished draft | Review it with the list in step 6. Give findings, and don't rewrite unless asked. |
| Doubts about building it at all | Go to step 7 |

## 1. Collect what's known

Read everything there is: notes, tickets, `assessment.md`, feedback, the current product. For each fact, note who said it or where it's from. Then sort what you have:

- Decided: a person with the say chose it
- Learned: users showed or said it, or data shows it
- Assumed: it sounds right and nobody checked

Mixing these up is how a guess becomes a requirement.

## 2. Ask once, for what's missing

Find the gaps that would change what gets built, and ask about them in one message, at most five, each with your suggested answer so it's quick to correct:

1. Who is this for, and what do they do today?
2. What gets better, by how much, and how is it measured now?
3. What must it never do?
4. What are we leaving out on purpose?
5. Who decides, and by when?

For an AI feature, add the questions in step 4. If nobody can answer now, write the PRD with the gaps under "Open questions". Never fill them in to make it look finished.

## 3. Write it

Use `assets/prd.template.md`. The order matters: a reader who stops after one page should have the problem, the people, the goal and what's out.

**Problem.** One real situation, with what it costs someone. If you can swap in another product and it still reads fine, it's too general.

**People.** The two or three who matter, by what they're trying to do and what limits them: time, hands, eyesight, language, a shared phone. Say who else is affected without using it, such as a parent, a customer or the person who cleans up mistakes.

**Goals.** Each has a number today, a target and a date. If nobody knows today's number, the first task is to measure it.

**Not doing.** What a reasonable person would expect to find here and won't, with the reason. This section prevents more arguments than any other.

**Requirements.** One line each, in this form, so they can be linked to stories and tests:

```markdown
- R4 (must): A parent can change an order until the cut-off
  - Check: change an order one minute before and one minute after the cut-off
  - Source: Kitchen call, 3 March
```

- One thing per requirement. If it has "and", split it.
- Describe what's true for the user, and leave the design open. "Parents see the cut-off before they choose", not "a yellow banner".
- `must` means you'd delay the launch without it. If more than about half are musts, ask which ones they'd really delay for.
- `Check` says how a person would find out if it's met. If you can't write one, the requirement isn't clear yet.
- `Source` is a person, a date, data, or "Assumed".
- Replace words like fast, easy, simple and secure with something that can be measured or seen.

## 4. Settle what's different about AI

If a model produces anything a user sees or relies on, the PRD needs these. Skip the section if there's no AI in it.

| Decision | Why it can't wait |
|---|---|
| What the model does, and what plain code does | Rules, sums and permissions belong in code |
| What a wrong answer costs, for whom | It sets how much checking you need |
| How often it may be wrong, and who agreed to that | "As accurate as possible" can't be tested or launched |
| What people see when it doesn't know | Otherwise it guesses, and looks sure |
| How someone notices a mistake and fixes it | People stop using what they can't correct |
| Where a person makes the final call | Required when it's about money, health, safety, rights or children |
| What data goes in, and who agreed | Privacy decided late means rebuilding |
| What happens when the model is down or slow | It will be |

## 5. Cut it to the first version

Find the smallest set of requirements that gives one person the whole benefit once. Mark the rest `should` or `could`, and move ideas nobody has asked for to "Not doing". A first version that does one job from start to finish teaches you more than four half-built jobs.

## 6. Review it

Read it as four people:

- The user: is my problem in here, in words I'd use?
- The engineer: could I start tomorrow, and would two of us build the same thing?
- The tester: can I check each requirement without asking anyone?
- The person who has to say no: can I see what it costs, what could go wrong and what was left out?

Then check: every requirement has a check and a source, nothing assumed is written as a fact, the numbers have a starting point, the unhappy cases are there, and it's under about three pages.

If the `docs-system` skill is available, its `check_docs.py` finds missing checks, missing sources and vague words.

## 7. Have someone challenge it

Before anyone builds something big, or hard to undo, have a person or a fresh agent argue against it with the five questions in `references/challenge.md`. They answer with build, change or drop. Reviewing asks if the PRD is clear. This asks if it should exist.

## 8. Keep it true

The PRD is right until someone learns something. When a decision changes, change the line, and add the date and reason to the change log at the bottom. Don't reuse the number of a requirement you removed. If the code and the PRD disagree, find out which is right before changing either.

## What to tell the user

Start with the open questions that would change the build, and who can answer each. Then the requirements you marked as assumed, what you left out, and where the file is. Don't paste the PRD into the chat.

## Next

`user-stories` turns the requirements into stories, and `technical-design` decides how to build them.
