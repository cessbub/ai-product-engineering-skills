# AI product engineering skills

Twelve skills that help one person build AI products with Claude Code, from the first client call to something safe to run.

A skill is a set of instructions Claude reads when your task matches it. You don't learn commands. You say what you need, and Claude follows steps that have been written down and tested, then leaves you a file you can use.

I made these because the model is rarely the only thing that breaks. The ticket was vague, the prompt had no way to say "not found", the import ran twice, or a log kept someone's bank details.

## How it helps day to day

| When this happens | Say this | What you get |
| --- | --- | --- |
| You open the project and forgot where you were | "Continue where we left off" | What's true, what changed since, and the next step done |
| A client call just ended | "Turn this call into tickets" | Tickets with quotes from the call, questions still open, a recap to send |
| A client asks what AI could do for them | "Where would AI help here?" | One pilot to start with, and what not to build |
| You start or inherit a repo | "Set this repo up for Claude Code" | A `CLAUDE.md` that matches the code, and safe permissions |
| Someone is typing numbers out of PDFs | "Pull these fields out of the invoices" | An extractor that shows its source and admits what it can't find |
| People keep asking what's in the documents | "Build a chat over our policies" | Answers with sources, only from what each person may see |
| People keep asking for numbers | "Let managers ask our database questions" | Agreed definitions, and answers tested against the right number |
| The AI gives bad answers | "Why does it keep getting this wrong?" | The causes, what to fix first, and tests so it stays fixed |
| An import ran twice, or lost rows | "Can I rerun this safely?" | Where data gets lost or doubled, with proof |
| Someone says it's finished | "Did we build what the spec says?" | Each requirement checked, with proof |
| Real customer data is coming | "Where does their data go, and what will it cost?" | A map of the data, a fix list, cost and waiting time |
| Launch is on Monday | "Are we production ready?" | Yes or no, and what's blocking it |
| You have to present or debug it yourself | "Teach me this code and quiz me" | A walk through the code, and notes on what you can explain |
| You're done for the day | "Wrap up for today" | A short progress file, so tomorrow starts here |

## What an answer looks like

This is from a test on the [practice project](examples/README.md) in this repo, a small invoice importer whose own test passes. I shortened it.

> **You:** the client wants to switch this on for real on monday. are we production ready?
>
> **Claude:** Not ready. I ran it on a copy with the sample invoices, and it saved wrong details, lost invoices and saved one twice, reporting success each time.
>
> - **An invoice can be paid twice.** A corrected invoice became two rows, 860.50 and 910.50. Allow one row per invoice.
> - **Invoices disappear.** Two of the five sample invoices never reached the table.
> - **If the model fails, it retries forever.** It made 100,000 calls before my test stopped it.
>
> Monday could be a side-by-side run, with finance still paying the current way.

## Install

In Claude Code:

```
/plugin marketplace add cessbub/ai-product-engineering-skills
```

```
/plugin install ai-product-engineering-skills@ai-product-engineering-skills
```

Start a new session, open a project, and say one of the lines from the table. If you're not sure which, ask "what should I do next on this project?" If Claude doesn't pick up a skill, name it: "use pipeline-review on this".

To use one skill only, copy its folder from `skills/` into `.claude/skills/` in your project. The reviewer goes in `.claude/agents/`. The scripts need Python 3.9 or later. One checker is written in TypeScript and needs Node 24 or later. There's nothing else to install.

## Two files keep the memory

Claude forgets a conversation when it ends, so what matters goes in the project.

| File | What it holds | Start from |
| --- | --- | --- |
| `CLAUDE.md` | What stays true: the business requirements, the architecture and the coding conventions | [This template](skills/client-repo-setup/assets/CLAUDE.template.md) |
| `progress.md` | What's happening now: the next step, what's done and how we know, what isn't working, what was decided, and what Claude assumed without asking | [This template](skills/product-engineering-workflow/assets/progress.template.md) |

I keep a `CLAUDE.md` in each project, so I don't explain the same things every session.

A script checks each file, because both go out of date. One finds files and commands that no longer exist. The other finds "done" items with no proof, and notes or commits newer than the file.

## One Claude, several roles

The same Claude does each job with a different skill loaded, so there's nothing extra to run.

| Area | Claude works as | Skills |
| --- | --- | --- |
| Product discovery | A discovery lead who asks before promising | [`ai-opportunity-assessment`](skills/ai-opportunity-assessment/SKILL.md), [`client-call-to-tickets`](skills/client-call-to-tickets/SKILL.md) |
| AI engineering | An AI engineer who measures before tuning | [`document-extraction`](skills/document-extraction/SKILL.md), [`rag-architecture`](skills/rag-architecture/SKILL.md), [`llm-error-analysis`](skills/llm-error-analysis/SKILL.md) |
| Data engineering | A data engineer who runs everything twice | [`pipeline-review`](skills/pipeline-review/SKILL.md), [`data-question-assistant`](skills/data-question-assistant/SKILL.md) |
| Software engineering | The person who asks where the data goes | [`pii-and-cost-check`](skills/pii-and-cost-check/SKILL.md) |
| Development quality | A careful teammate and a patient tutor | [`client-repo-setup`](skills/client-repo-setup/SKILL.md), [`implementation-audit`](skills/implementation-audit/SKILL.md), [`teach-me-the-code`](skills/teach-me-the-code/SKILL.md) |
| All of them | A project lead who keeps track | [`product-engineering-workflow`](skills/product-engineering-workflow/SKILL.md) picks the next step, saves progress, and runs the [31-point go-live check](skills/product-engineering-workflow/references/production-checklist.md) |

The reviewer is the exception. Ask "are we production ready?" about something Claude just built, and the question goes to an [independent reviewer](agents/independent-reviewer.md), a separate agent that didn't see the work being done and isn't given the tools to edit it.

[How it works](docs/how-it-works.md) has the full picture, and the [skills catalog](docs/skills-catalog.md) shows what each skill needs, what it leaves behind and what comes next.

They share a few habits:

- Scripts do the counting and checking. A quote in a ticket is looked up in the call, and a line of code in an audit is looked up in the repo.
- Claude can say "I don't know". Unclear cases become questions for a person.
- Nothing gets sent, deployed or deleted without your yes.

## When you don't need this

Skip it for a typo, a one-off script or a quick prototype with made-up data. Plain Claude is faster there.

It isn't always better on bigger tasks either. In short, tidy tests, Claude did about as well without the skills. What they add is the same steps each time, files you can hand to someone, and scripts that catch made-up quotes and wrong counts. The [test results](docs/test-results.md) include the runs where a skill made no difference or did worse.

## Read more

- [Practice projects](examples/README.md): two small apps, broken on purpose, with answer lists
- [Field notes](docs/field-notes.md): what teams at Uber, Dropbox, LinkedIn and others learned, and what I changed because of it
- [Scope](docs/scope.md): what I left out, and the repos I learned from
- [Changelog](CHANGELOG.md)

## Changing a skill

[CLAUDE.md](CLAUDE.md) has the rules for this repo. Run these before you commit:

```bash
python3 -m unittest discover -s tests
```

```bash
node --test skills/document-extraction/assets/verify-extraction.test.ts
```

[MIT license](LICENSE)
