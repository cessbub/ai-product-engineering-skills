---
name: product-engineering-workflow
description: Take an AI product from a client conversation to something running safely, by working out which stage the project is at and which skill to use next. Use this when someone starts a new AI build, asks "what should I do next on this project", "how do I take this from idea to production", "is this ready to ship", or picks up a half-finished AI project and needs to see what was skipped. Covers five stages, which are product discovery, AI engineering, data engineering, software engineering and development quality. If the request clearly fits one of the other skills in this pack, use that one directly.
---

# Product engineering workflow

Find the stage the project is at, check the gate before it, and do the next piece of work. Most AI projects go wrong by skipping a stage, such as building before anyone agreed what a wrong answer costs.

## The stages

| Stage | Question to answer | Skill | What it leaves behind |
|---|---|---|---|
| 1. Discovery | What was asked for, and what is still open? | `client-call-to-tickets` | `tickets.json`, `recap.md` |
| 2. AI engineering | What does the model do, and how do we know it's right? | `document-extraction` to build, `llm-error-analysis` to improve | Schema, checks, `eval-cases.jsonl` |
| 3. Data engineering | Does the data arrive once, complete and correct? | `pipeline-review` | Findings with a test for each |
| 4. Software engineering | Is it safe to run, and what does it cost? | `pii-and-cost-check` | Data map, cost per document |
| 5. Development quality | Can Claude and the next developer work here without being briefed again? | `client-repo-setup` | `CLAUDE.md`, permissions |

Stage 5 comes last in the table but starts first. Set up the project's `CLAUDE.md` on day one, then update it whenever a stage settles something.

## How to use it

1. Read the project's `CLAUDE.md`, README and tickets, then the code. Judge the stage from what exists. A plan saying "evals: done" isn't evidence that evals exist.
2. Check the gates below in order. The first one that fails is where to work next.
3. Tell the user the stage, the evidence, and the one next step. Then use that skill.
4. Write what was decided into `CLAUDE.md`, so the next session starts from it.

Match the effort to the risk. A two-day prototype with made-up data needs stage 1 and a handful of evals. A system that reads people's payslips needs all five.

## Gates

**Before building:** each ticket has a way to tell it's done. Someone has said what a wrong answer costs. Questions that could change the design have an answer or an agreed fallback.

**Before showing the client:** the evals run, and you've read the failures yourself. The demo uses an input nobody tuned the prompt on. You can say what it gets wrong.

**Before real data goes in:** you know where personal data is stored, logged and sent, and the client agreed to it. Running the same input twice doesn't create two records. A failed document ends up somewhere a person will see it.

**Before calling it done:** there's a cost per document and a spending limit. Someone finds out when it breaks. Another person can run it using only the repo. A fresh session that didn't write the code has reviewed it, because the one that wrote it tends to agree with itself.

If the user wants to go past a gate, say what the risk is in one line and carry on. It's their call. Record it in `CLAUDE.md` under open risks. The exception is real personal data: get a clear yes from whoever owns that data first.

## What to report

- The stage, with the file or test that shows it
- The first gate that isn't met
- The one next step, and the skill for it
- Anything skipped on purpose
