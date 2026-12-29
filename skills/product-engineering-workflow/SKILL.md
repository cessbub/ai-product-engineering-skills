---
name: product-engineering-workflow
description: Take an AI product from a client conversation to something running safely, by working out which stage the project is at and which skill to use next. Use this when someone starts a new AI build, asks "what should I do next on this project", "how do I take this from idea to production", "is this ready to ship", "are we production ready", "can we go live", "continue where we left off", "what was I doing", "wrap up for today", or asks Claude to act as a persona (discovery lead, product designer, AI engineer, data engineer, privacy and cost checker, tech lead or project lead), or picks up a half-finished AI project and needs to see what was skipped. Covers five stages, which are product discovery, AI engineering, data engineering, software engineering and development quality. If the request clearly fits one of the other skills in this pack, use that one directly.
---

# Product engineering workflow

Find the stage the project is at, check the gate before it, and do the next piece of work. Most AI projects go wrong by skipping a stage, such as building before anyone agreed what a wrong answer costs.

## The stages

| Stage | Question to answer | Skill | What it leaves behind |
|---|---|---|---|
| 1. Discovery | What hurts, where would AI help, and what was asked for? | `customer-feedback-analysis`, `ai-opportunity-assessment` to choose, `client-call-to-tickets` to scope | `assessment.md`, `tickets.json`, `recap.md` |
| 1b. Product design | What exactly are we building, for whom, and can they use it? | `prd-writer`, `user-stories`, `uat-scenarios`, `docs-system` | A PRD, stories, UAT scenarios and what's not covered |
| 2. AI engineering | What does the model do, and how do we know it's right? | `document-extraction` or `rag-architecture` to build, `llm-error-analysis` to improve | Checks in code, tested search, `eval-cases.jsonl` |
| 3. Data engineering | Does the data arrive once, complete and correct? Can people ask it questions and get the right number? | `pipeline-review`, `data-question-assistant` | Findings with a test for each, checked definitions |
| 4. Software engineering | How should it be built? Is it safe to run, what does it cost, and what do we do when it breaks? | `technical-design`, `pii-and-cost-check`, `incident-response` | A design, a data map, cost per document, incident notes |
| 5. Development quality | Did we build what was agreed? Can people explain it and work on it without being briefed again? | `client-repo-setup`, `implementation-audit`, `teach-me-the-code` | `CLAUDE.md`, `audit.md`, `learning-notes.md` |

Stage 5 comes last in the table but starts first. Set up the project's `CLAUDE.md` on day one, then update it whenever a stage settles something.

## Work as a persona

When someone asks you to act as a role, such as a discovery lead, data engineer or tech lead, read `references/personas.md`. It gives each role its skills, its order of work, what it asks first and what it won't do. Without a request, pick the role that fits and name it in one line.

## Pick up where you left off

Chat history disappears, so the state of the work lives in `progress.md` in the project. When someone says "continue", or opens a project that has one, read it first and check that it's still true:

```bash
python3 <skill-folder>/scripts/check_progress.py path/to/project
```

The script finds "done" items with no proof, proof files that aren't there, and commits or notes newer than the file. Then run the tests yourself. Newer decisions and code win over an old next step.

Tell the user in a few lines where things stand, what the file got wrong, and what you'll do next. Then do that one step. If you find something else broken on the way, report it and leave it, unless the step needs it.

## Wrap up

When someone says "wrap up", or you've finished a step, update `progress.md` so a stranger could carry on tomorrow. Start from `assets/progress.template.md` if there isn't one.

- One next step, small enough to finish in a sitting. It can be a question for someone, when their answer decides what comes after.
- "Done" only with proof: a test, a file or a command, and what it showed. If it's written and not run, say so. Failing tests and missing pieces go under "Not working", so nobody finds them by surprise.
- Every choice you made without asking goes under "Assumed", with what breaks if it's wrong and who to ask. When someone confirms it, move it to "Decided".
- Replace a decision that changed. Keep the date and the reason.
- Keep it under a page. It's the state of the work now, and git has the history.

Rules that last go in `CLAUDE.md`. What's happening this week goes in `progress.md`. Run the script again before you stop, and don't commit unless the user asked.

## How to use it

1. Read the project's `CLAUDE.md`, README and tickets, then the code. Judge the stage from what exists. A plan saying "evals: done" isn't evidence that evals exist.
2. Check the gates below in order. The first one that fails is where to work next.
3. Tell the user the stage, the evidence, and the one next step. Then use that skill.
4. Write it down: this week's decisions in `progress.md`, and rules that last in `CLAUDE.md`. If the user asked for a review only, put it in your report and leave their files alone.

A small change doesn't need any of this. Fix the typo, run the test, and move on.

If something is an experiment, write that in `progress.md`. Its code doesn't go into the product until it passes the same gates as everything else, because throwaway code tends to stay.

Match the effort to the risk. A two-day prototype with made-up data needs stage 1 and a handful of evals. A system that reads people's payslips needs all five.

## Gates

**Before building:** each ticket has a way to tell it's done. Someone has said what a wrong answer costs. Questions that could change the design have an answer or an agreed fallback.

**Before showing the client:** `implementation-audit` shows what was agreed against what was built. The evals run, and you've read the failures yourself. The demo uses an input nobody tuned the prompt on. The person presenting can explain how it works and what it gets wrong.

**Before real data goes in:** you know where personal data is stored, logged and sent, and the client agreed to it. Running the same input twice doesn't create two records. A failed document ends up somewhere a person will see it.

**Before going live:** real people have done the must-have UAT scenarios. Then go through `references/production-checklist.md` line by line, with evidence for each. It covers mistakes, access, failures, alerts, cost, going back a version and who looks after it. Someone who didn't write the code has to do this review. If you worked on it in this conversation, hand it to the `independent-reviewer` agent, or to any fresh agent if that one isn't installed. Send only the folder and the question. Your summary of the work would tell it what to think. Then pass on its answer as it is, and save its report. If no other agent is available, you can list problems and you can't say "ready".

**After going live:** the business number this was built for is compared with what it was before. A named person reads a sample of outputs each week, every new failure becomes an eval, and the checklist is gone through again after a big change.

If the user wants to go past a gate, say what the risk is in one line and carry on. It's their call. Record it in `CLAUDE.md` under open risks. There are two exceptions. Real personal data needs a clear yes from whoever owns it. A decision about someone's money, health, job, rights or safety needs a person making the final call.

## What to report

For a question about going live, start with "ready", "ready for a small group" or "not ready", then the blockers. Group related ones and give at most five in chat, each with evidence and the smallest fix. Say what could go ahead sooner, such as a side-by-side run, and name the first fix with the skill for it. Save the full list as `production-review.md`.

Otherwise:

- The stage, with the file or test that shows it
- The first gate that isn't met
- The one next step, and the skill for it
- Anything skipped on purpose, also written under "Risks we accepted"
