---
name: product-engineering-workflow
description: Use this to pick up a project where it was left, find its next step, save progress at the end of a day, hand work over, or decide if it's ready to go live. Also when asked to act as a role, such as product designer or data engineer.
---

# Product engineering workflow

Find the stage the project is at, check the gate before it, and do the next piece of work. Most AI projects go wrong by skipping a stage, such as building before anyone agreed what a wrong answer costs.

## When to use this

Use this when someone starts a new AI build, asks "what should I do next on this project", "how do I take this from idea to production", "are we production ready", "can we go live", "continue where we left off", "hand this over", "what's out of date" or "wrap up for today", or picks up a half-finished project and needs to see what was skipped. Also use it when someone says "act as my" followed by a role, such as discovery lead, product researcher, product designer, tech lead, software engineer, AI engineer, data engineer, data analyst, reliability engineer or SRE, support engineer, hardware engineer, security and privacy checker or project lead. If the request clearly fits one of the other skills in this pack, use that one directly.

## The stages

| Stage | Question to answer | Skill | What it leaves behind |
|---|---|---|---|
| 1. Discovery | What hurts, where would AI help, and what was asked for? | `problem-framing`, `customer-feedback-analysis`, `market-analysis`, `ai-opportunity-assessment` and `business-case` to choose, `client-call-to-tickets` to scope | `assessment.md`, `tickets.json`, `recap.md` |
| 1b. Product design | What exactly are we building, for whom, and can they use it? | `prioritize-work`, `prd-writer`, `user-stories`, `uat-scenarios`, `docs-system` | A PRD, stories, UAT scenarios and what's not covered |
| 2. AI engineering | Does this need a model, what does it do, and how do we know it's right? | `ai-approach` to choose, `eval-driven-development` to measure, `document-extraction`, `rag-architecture` or `ml-project` to build, `llm-error-analysis` to improve | A baseline, checks in code, tested search, `eval-cases.jsonl` |
| 3. Data engineering | Does the data arrive once, complete and correct? Can people ask it questions and get the right number? | `pipeline-review`, `product-metrics`, `metric-report`, `data-question-assistant` | Findings with a test for each, checked definitions |
| 4. Software engineering | How should it be built, tested and released? Is it safe, and what does it cost? | `technical-design`, `ship-a-feature`, `testing-strategy`, `pull-request`, `ci-pipeline`, `security-check`, `pii-and-cost-check` | A design, tested changes, a data map, cost per document |
| 4b. Operations | Is it healthy, and what do we do when it isn't? | `production-watch`, `incident-response`, `support-case`, `kubernetes-ops`, `infrastructure-review` | Alerts that matter, incident notes, solved cases |
| 5. Development quality | Did we build what was agreed? Can people explain it and work on it without being briefed again? | `client-repo-setup`, `ai-assisted-coding`, `debugging`, `clean-code`, `review-changes`, `implementation-audit`, `teach-me-the-code` | `CLAUDE.md`, `audit.md`, `learning-notes.md` |

For firmware on a real device, use `hardware-tuning` in stage 4.

For the client side of any stage, use `client-engagement` for roles, decisions and risks, and `client-communication` for what you send them.

Stage 5 comes last in the table but starts first. Set up the project's `CLAUDE.md` on day one, then update it whenever a stage settles something.

## Design with the Elephant-Goldfish Model

Use Google's Elephant-Goldfish Model (EGM) to design a new product or feature before anyone builds it. The elephant is the session that knows the project and writes the design. The goldfish are new agents that read only the design and the files it points to, so they notice what the elephant took for granted.

EGM is a separate plugin, and its skills don't load by themselves. Find the `installPath` of `egm@egm` in `~/.claude/plugins/installed_plugins.json`, read `docs/claude.md` and the `SKILL.md` you need under `skills/`, and follow it. `${CLAUDE_PLUGIN_ROOT}` in those files means that `installPath`.

| The work | EGM skills, in order |
|---|---|
| A new product, a big feature, or a change to how the system fits together | `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-resolve` |
| A small feature or a refactor | `egm-lite` |
| A typo, a wording or styling tweak, a quick bug fix | None. Make the change and test it |

Start from what stage 1 and 1b left behind, such as the PRD and stories, so nobody answers the same questions twice. Use `technical-design` for the questions the draft has to answer about data, failures and the way back. Keep the approved design in `docs/designs/`.

If the plugin isn't installed, say so and point to https://github.com/google/elephant-goldfish-model. Until it is, write the design with `technical-design` and give the file to a new agent with none of the conversation. If the user wants to skip the review, treat it like any other gate.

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

## Hand work over

When work moves to another role, person, session or AI tool, follow `references/handoffs.md`. The sender lists the files, what's decided, what isn't and what was assumed. The receiver reads the files, then accepts it or sends it back.

`references/artifact-registry.md` lists what each skill leaves behind and when it counts as finished. For a project with a PRD, stories and a design, keep its own list in `docs/artifacts.md` and run:

```bash
python3 <skill-folder>/scripts/check_handoffs.py path/to/project
```

It finds work that was made from an older version of its source, such as a design from before the PRD changed. A file that exists isn't proof that it's current.

## How to use it

1. Read the project's `CLAUDE.md`, README and tickets, then the code. Judge the stage from what exists. A plan saying "evals: done" isn't evidence that evals exist.
2. Check the gates below in order. The first one that fails is where to work next.
3. Tell the user the stage, the evidence, and the one next step. Then use that skill.
4. Write it down: this week's decisions in `progress.md`, and rules that last in `CLAUDE.md`. If the user asked for a review only, put it in your report and leave their files alone.

A small change doesn't need any of this. Fix the typo, run the test, and move on.

If something is an experiment, write that in `progress.md`. Its code doesn't go into the product until it passes the same gates as everything else, because throwaway code tends to stay.

Match the effort to the risk. A two-day prototype with made-up data needs stage 1 and a handful of evals. A system that reads people's payslips needs all five.

## Gates

**Before building:** each ticket has a way to tell it's done. Someone has said what a wrong answer costs. Questions that could change the design have an answer or an agreed fallback. For a new product or feature, fresh reviewers have read the design, and the user approved it after their findings were dealt with.

**Before showing the client:** `implementation-audit` shows what was agreed against what was built. The evals run, and you've read the failures yourself. The demo uses an input nobody tuned the prompt on. The person presenting can explain how it works and what it gets wrong.

**Before real data goes in:** you know where personal data is stored, logged and sent, and the client agreed to it. Running the same input twice doesn't create two records. A failed document ends up somewhere a person will see it.

**Before going live:** real people have done the must-have UAT scenarios. Then go through `references/production-checklist.md` line by line, with evidence for each. It covers mistakes, access, failures, alerts, cost, going back a version and who looks after it. Someone who didn't write the code has to do this review. If you worked on it in this conversation, hand it to the `independent-reviewer` agent, or to any fresh agent if that one isn't installed. Send only the folder and the question. Your summary of the work would tell it what to think. Then pass on its answer as it is, and save its report. If no other agent is available, you can list problems and you can't say "ready".

**After going live:** the business number, chosen with `product-metrics`, is compared with what it was before. A named person reads a sample of outputs each week, every new failure becomes an eval, and the checklist is gone through again after a big change.

If the user wants to go past a gate, say what the risk is in one line and carry on. It's their call. Record it in `progress.md` under "Risks we accepted". There are two exceptions. Real personal data needs a clear yes from whoever owns it. A decision about someone's money, health, job, rights or safety needs a person making the final call.

## What to report

For a question about going live, start with "ready", "ready for a small group" or "not ready", then the blockers. Group related ones and give at most five in chat, each with evidence and the smallest fix. Say what could go ahead sooner, such as a side-by-side run, and name the first fix with the skill for it. Save the full list as `production-review.md`.

Otherwise:

- The stage, with the file or test that shows it
- The first gate that isn't met
- The one next step, and the skill for it
- Anything skipped on purpose, also written under "Risks we accepted"
