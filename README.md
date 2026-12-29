# AI product engineering skills

**44 skills and one reviewer that help one person build AI products with Claude Code, from the first client call to something safe to run.**

---

AI makes a demo fast. Then real people use it, and it breaks in places the demo never showed:

- The client changed their mind halfway through the call, and nobody wrote it down.
- The AI had no way to say "I don't know", so it made up an invoice number that looked right.
- The data arrived twice, or not at all, and the job still said "done".
- The tests passed because they tested very little.

Only one of those is about the AI model. The rest is everyday product and engineering work that's easy to skip when building is this quick.

---

## What this is

A skill is a set of instructions that Claude reads when your task matches it. Each one here covers a job where AI products often go wrong: the steps, the usual mistakes, and what "done" means.

You don't learn commands. You say what you need, and you end up with a file you can use, such as tickets, a test set or a list of what's blocking your launch.

---

## How each agent helps you build an AI product

An AI product engineer takes an idea from the first client conversation to something people rely on, often alone. Each agent covers one part of that job.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/agents-dark.svg">
  <img src="assets/agents-light.svg" width="100%" alt="How each agent helps build an AI product, in five stages. Decide: discovery lead, product researcher and product designer. Prototype: tech lead and AI engineer. Harden: data engineer, software engineer and security checker. Then the independent reviewer says whether it's ready. Run: reliability engineer and support engineer. Learn: data analyst and AI engineer. What you learn leads back to Decide. The project lead keeps track through every stage.">
</picture>

| What the job asks of you | Who helps | For example |
| --- | --- | --- |
| **Work out what to build**, and question what people ask for | Discovery lead, product researcher, product designer | The client asks for a chatbot. The real problem is that nobody can see where an order is. |
| **Prototype fast** with an LLM | Tech lead, AI engineer | A first version reads 20 real invoices, and you know which ones it gets wrong. |
| **Do the data work**: bring it in, shape it, move it | Data engineer, tech lead | The nightly import can run twice without doubling an order. |
| **Make the demo safe to run** | Software engineer, independent reviewer | It has tests, a way back, and a yes from someone who didn't build it. |
| **Own security, reliability and cost** | Security and privacy checker, reliability engineer | No customer can open another customer's file, and you know what each document costs. |
| **Measure real use**, then improve | Data analyst, AI engineer, support engineer | Half the people stop at the upload step, so that's what you fix next. |
| **Be the person clients talk to**, and write things down | Project lead, discovery lead, tech lead | You tell the client about a delay the same day, with a new date and what you need from them. |

You still talk to the client, make the decisions and say yes before anything goes out. A hardware engineer joins if the product runs on a device.

Not sure what to type? [What to say](docs/what-to-say.md) lists a phrase for each situation.

---

## Harness architecture

A harness is everything around the AI model that keeps its work on track. This one has five layers, and a reviewer who stands outside them.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/harness-dark.svg">
  <img src="assets/harness-light.svg" width="100%" alt="Harness architecture. Five layers from top to bottom: human, agent, skills, checks, and project and tools. The human gives plain words to the agent, the agent follows skills, skills run checks, and checks run against the project. Work that fails a check goes back to the agent. A separate independent reviewer tests a copy of the project and gives the human a yes or no with proof.">
</picture>

| Layer | What it does | In this repo |
| --- | --- | --- |
| **Human** | Decides what matters and approves anything that can't be undone | You |
| **Agent** | Works as the right persona, picks the skills, asks when it's unsure | Claude Code |
| **Skills** | Hold the know-how for one kind of job. They don't know your project. | [`skills/`](docs/skills-catalog.md) |
| **Checks** | Hold the agent to the facts. A quote is looked up in the call, a line of code in the repo. | Scripts inside each skill |
| **Project and tools** | Hold the code, the data and the memory | Your repo |
| **Reviewer** | Says whether finished work holds up | [`agents/`](agents/independent-reviewer.md) |

### Where the memory lives

Claude forgets a conversation when it ends, so what matters is written down in two files:

| File | What it holds | Start from |
| --- | --- | --- |
| `CLAUDE.md` | What stays true: the business requirements, the architecture and the coding conventions | [This template](skills/client-repo-setup/assets/CLAUDE.template.md) |
| `progress.md` | What's happening now: the next step, what's done and how we know, what was decided, and what Claude assumed without asking | [This template](skills/product-engineering-workflow/assets/progress.template.md) |

I keep a `CLAUDE.md` in each project, so I don't explain the same things every session. [The architecture page](docs/how-it-works.md) says more about each layer and what it must not do.

---

## Agent personas: one agent, many roles

The same Claude becomes a different persona when it loads different skills. There's nothing to deploy. Say who you need, or say what you need and it picks.

| Persona | Core skills | Typical workflow | Say this |
| --- | --- | --- | --- |
| **Discovery lead** | `customer-feedback-analysis` + `problem-framing` + `ai-opportunity-assessment` + `business-case` + `client-call-to-tickets` | Calls and feedback → the real problem → where AI fits → build or buy → recap | "Act as my discovery lead" |
| **Product designer** | `prioritize-work` + `prd-writer` + `user-stories` + `uat-scenarios` + `docs-system` | Problem → what comes first → PRD → journey → stories → test scenarios → real people try it | "Act as my product designer" |
| **Product researcher** | `customer-feedback-analysis` + `market-analysis` + `user-stories` | Collect feedback → find what hurts → compare with competitors → trend report | "Act as my product researcher" |
| **Software engineer** | `ship-a-feature` + `ai-assisted-coding` + `testing-strategy` + `debugging` + `clean-code` + `review-changes` + `pull-request` + `ci-pipeline` | Requirement → design → code → test → clean up → pull request → release | "Act as my software engineer" |
| **AI engineer** | `ai-approach` + `eval-driven-development` + `document-extraction`, `rag-architecture` or `ml-project` + `llm-error-analysis` | AI or plain code → baseline → simplest version → read the failures → fix one thing → compare | "Act as my AI engineer" |
| **Data engineer** | `pipeline-review` + `data-question-assistant` | Trace the data → run it twice → break it on purpose → fix in a safe order | "Act as my data engineer" |
| **Data analyst** | `product-metrics` + `metric-report` + `data-question-assistant` | What to measure → "last week's active users" → find the table → SQL → chart → report | "Act as my data analyst" |
| **Reliability engineer (SRE)** | `production-watch` + `incident-response` + `kubernetes-ops` + `infrastructure-review` | Alert → how bad is it → root cause → fix → tell people | "Act as my SRE" |
| **Support engineer** | `support-case` + `customer-feedback-analysis` | Device offline → search the logs → root cause → diagnosis → update the ticket | "Act as my support engineer" |
| **Hardware engineer** | `hardware-tuning` + `ci-pipeline` + `testing-strategy` | Tune → flash → measure → analyse → repeat until it passes | "Act as my hardware engineer" |
| **Security and privacy checker** | `security-check` + `pii-and-cost-check` | List what's worth stealing → try to reach it → map the data → measure cost → fix list | "Act as my security checker" |
| **Tech lead** | `client-repo-setup` + `technical-design` + `implementation-audit` + `teach-me-the-code` | Set up the repo → design the hard parts → compare with the spec → explain it | "Act as my tech lead" |
| **Project lead** | `product-engineering-workflow` + `client-engagement` + `client-communication` | Who decides → what could go wrong → where are we → one next step → update the client | "Act as my project lead" |
| **Independent reviewer** | [Its own agent](agents/independent-reviewer.md) | Copy the project → run it → yes or no, with proof | "Are we production ready?" |

Each persona also has a first question it asks and things it won't do. The data engineer won't test on a live database, and the discovery lead won't promise a date. They're all in [personas.md](skills/product-engineering-workflow/references/personas.md).

### The product designer, up close

This persona speaks for the person who'll use the product, from the first PRD to the last user test.

| Step | What Claude does | What you have at the end |
| --- | --- | --- |
| **1. Understand** | Reads the evidence, and separates what's decided, learned and assumed | One real situation, with what it costs someone |
| **2. Write the PRD** | Asks at most five questions, then writes requirements with a check and a source | What's in, what's out, and what happens when the AI is wrong |
| **3. Map the journey** | Starts before the feature and ends after it | Where people are, and what goes wrong there |
| **4. Write user stories** | Adds the moments people forget: the first time, a mistake, no permission, an unsure AI | Stories two people would build the same way |
| **5. Plan UAT** | Turns stories into everyday situations, with tasks that don't give away the steps | Scenarios, who to invite, and a script for the session |
| **6. Test with people** | Rehearses first, then helps you record what people did and said | A result with a real person's name on it |
| **7. Connect the docs** | Links every requirement to its story and its test | A table that shows what nobody has covered |

It won't invent what a user said, and it won't mark a test as passed that no person ran. A script checks both the links and the names.

**The reviewer is the one persona that's a separate agent.** Whoever builds something tends to agree with themselves. The reviewer hasn't seen the work being done, and isn't given the tools to edit it.

---

## The handoff protocol

Things get lost when work moves from one role to the next. One person knew it was a guess, and the next one read it as a fact. So each role hands over files, and the next role has to accept them or send them back.

| From → to | What's handed over | Sent back when |
| --- | --- | --- |
| **Discovery lead → product designer** | The problem, with proof | It's a solution with no problem behind it |
| **Product designer → fresh reviewer** | The PRD, before anyone builds it. The answer is build, change or drop. | There's nothing to check in it, only wishes |
| **Product designer → tech lead** | The PRD and stories, agreed by a person | A must-have can't be checked |
| **Tech lead → engineers** | The design, with failures and a way back | It names tools and not decisions |
| **AI engineer → software engineer** | The feature, its evals and the scores | There's a demo and no evals |
| **Engineers → independent reviewer** | The change, and the output of the tests | Nobody ran it |
| **Reviewer → reliability engineer** | A yes or no, with proof for each line | A "ready" has no proof |

A handoff note takes about five lines: what's decided, what isn't, what was assumed, what was checked and where to start. The [full protocol](skills/product-engineering-workflow/references/handoffs.md) has the rest. Small fixes don't need it.

---

## Artifact registry

Every skill has a finish line. These are the main files, in the order they're made:

| Artifact | Made by | Finished when |
| --- | --- | --- |
| `docs/product/problem.md` | `problem-framing` | It has no solution in it |
| `docs/product/prd.md` | `prd-writer` | Each requirement has a check and a source, and a person agreed |
| `docs/product/user-stories.md` | `user-stories` | Every must-have requirement has one |
| `docs/design/` | `technical-design` | It covers failure and the way back |
| `evals/` | `eval-driven-development` | It beats a simple baseline |
| A pull request | `pull-request` | Checks pass, and someone approved |
| `docs/product/uat.md` | `uat-scenarios` | A named person ran the must-haves |
| `production-review.md` | `product-engineering-workflow` | Each line has evidence |
| `docs/incidents/` | `incident-response` | The cause has evidence |

The [full registry](skills/product-engineering-workflow/references/artifact-registry.md) covers all 44 skills.

**A file that exists can still be out of date.** If the PRD changes after the design was made, the design still looks finished. Each project keeps a short list of its artifacts and the version each one was made from, and a script finds whatever stands on an old one. It also refuses an agreement with an AI's name on it.

---

## Plain Claude or these skills?

Plain Claude is good. In my tests it often did as well without the skills, so here's what they change:

| | Plain Claude | With these skills |
| --- | --- | --- |
| **Steps** | Decided fresh each time | The same each time, and you can read and change them |
| **Results** | Sometimes files, sometimes chat | The same files each time, ready to hand to someone |
| **Quotes, counts and code lines** | Checked if Claude thinks of it | Looked up by a script |
| **"Is it ready?"** | Answered by the one who built it | Answered by a separate reviewer |
| **Next session** | Starts from what's in the files | Starts from a progress file that gets checked |
| **Small tasks** | All you need | Too much |

Skip the skills for a typo, a one-off script or a quick prototype with made-up data. The [test results](docs/test-results.md) include the runs where a skill made no difference or did worse.

---

## Core principles

| Principle | In one line |
| --- | --- |
| **Proof before "done"** | Reading the code isn't proof. Running it is. |
| **"I don't know" is a good answer** | Unclear cases become questions for a person. |
| **Scripts do the counting** | Claude reads and judges. Code adds up and looks things up. |
| **Simplest thing first** | A form, a saved query or a rule often beats AI. |
| **Built for a bad day** | Who gets told, what limits the cost, and how to go back. |
| **Your yes comes first** | Nothing gets sent, deployed or deleted without it. |

---

## Skills catalog

43 skills in eight areas, plus one that ties them together. The [full catalog](docs/skills-catalog.md) says what each one does, what it needs, which files it leaves behind and what usually comes next.

| Area | Skills |
| --- | --- |
| **Product discovery** | [problem-framing](skills/problem-framing/SKILL.md), [customer-feedback-analysis](skills/customer-feedback-analysis/SKILL.md), [market-analysis](skills/market-analysis/SKILL.md), [ai-opportunity-assessment](skills/ai-opportunity-assessment/SKILL.md), [business-case](skills/business-case/SKILL.md), [client-call-to-tickets](skills/client-call-to-tickets/SKILL.md) |
| **Product design** | [prioritize-work](skills/prioritize-work/SKILL.md), [prd-writer](skills/prd-writer/SKILL.md), [user-stories](skills/user-stories/SKILL.md), [uat-scenarios](skills/uat-scenarios/SKILL.md), [docs-system](skills/docs-system/SKILL.md) |
| **AI engineering** | [ai-approach](skills/ai-approach/SKILL.md), [eval-driven-development](skills/eval-driven-development/SKILL.md), [document-extraction](skills/document-extraction/SKILL.md), [rag-architecture](skills/rag-architecture/SKILL.md), [ml-project](skills/ml-project/SKILL.md), [llm-error-analysis](skills/llm-error-analysis/SKILL.md) |
| **Data engineering** | [pipeline-review](skills/pipeline-review/SKILL.md), [product-metrics](skills/product-metrics/SKILL.md), [metric-report](skills/metric-report/SKILL.md), [data-question-assistant](skills/data-question-assistant/SKILL.md) |
| **Software engineering** | [technical-design](skills/technical-design/SKILL.md), [ship-a-feature](skills/ship-a-feature/SKILL.md), [testing-strategy](skills/testing-strategy/SKILL.md), [pull-request](skills/pull-request/SKILL.md), [ci-pipeline](skills/ci-pipeline/SKILL.md), [security-check](skills/security-check/SKILL.md), [pii-and-cost-check](skills/pii-and-cost-check/SKILL.md), [hardware-tuning](skills/hardware-tuning/SKILL.md) |
| **Operations** | [production-watch](skills/production-watch/SKILL.md), [incident-response](skills/incident-response/SKILL.md), [support-case](skills/support-case/SKILL.md), [kubernetes-ops](skills/kubernetes-ops/SKILL.md), [infrastructure-review](skills/infrastructure-review/SKILL.md) |
| **Development quality** | [client-repo-setup](skills/client-repo-setup/SKILL.md), [ai-assisted-coding](skills/ai-assisted-coding/SKILL.md), [debugging](skills/debugging/SKILL.md), [clean-code](skills/clean-code/SKILL.md), [review-changes](skills/review-changes/SKILL.md), [implementation-audit](skills/implementation-audit/SKILL.md), [teach-me-the-code](skills/teach-me-the-code/SKILL.md) |
| **Client work** | [client-engagement](skills/client-engagement/SKILL.md), [client-communication](skills/client-communication/SKILL.md) |
| **All of them** | [product-engineering-workflow](skills/product-engineering-workflow/SKILL.md) |

`product-engineering-workflow` also runs the [31-point go-live check](skills/product-engineering-workflow/references/production-checklist.md).

---

## See it work

This is a shortened answer from a test on a [practice project](examples/README.md) in this repo, a small invoice importer whose own test passes.

> **You:** the client wants to switch this on for real on monday. are we production ready?
>
> **Claude:** Not ready. I ran it on a copy with the sample invoices, and it saved wrong details, lost invoices and saved one twice, reporting success each time.
>
> - **An invoice can be paid twice.** A corrected invoice became two rows, 860.50 and 910.50. Allow one row per invoice.
> - **Invoices disappear.** Two of the five sample invoices never reached the table.
> - **If the model fails, it retries forever.** It made 100,000 calls before my test stopped it.
>
> Monday could be a side-by-side run, with finance still paying the current way.

---

## Installation

### Claude Code plugin

```
/plugin marketplace add cessbub/ai-product-engineering-skills
```

```
/plugin install ai-product-engineering-skills@ai-product-engineering-skills
```

Start a new session, open a project, and say [one of these lines](docs/what-to-say.md). Not sure which? Ask "what should I do next on this project?" If Claude doesn't pick up a skill, name it: "use pipeline-review on this".

### If the right skill doesn't load

Claude Code gives all your skill descriptions together about 1% of the context window. With an older model, or many other plugins, some get left out, and Claude picks fewer skills by itself. Two things help:

- Name the skill or the role: "use problem-framing" or "act as my product designer".
- Allow more room, by adding this to `.claude/settings.json`:

```json
{ "skillListingBudgetFraction": 0.05 }
```

Even with enough room, Claude doesn't always load one. In my last test, the right skill loaded for about 3 out of 4 requests. The [test results](docs/test-results.md) have the details.

### One skill only

Copy its folder from `skills/` into `.claude/skills/` in your project. The reviewer goes in `.claude/agents/`.

### What you need

Python 3.9 or later for the scripts. One checker is written in TypeScript and needs Node 24 or later. Some skills work with tools your team already has, such as Sentry, Grafana, GitLab, Terraform or a Kubernetes cluster. They don't install those or sign you in, and when there's no access they give you the command to run.

---

## Read more

| Page | What's in it |
| --- | --- |
| [What to say](docs/what-to-say.md) | A phrase for each everyday situation |
| [Practice projects](examples/README.md) | Two small apps, broken on purpose, with answer lists |
| [Test results](docs/test-results.md) | What was tested, and where the skills didn't help |
| [Field notes](docs/field-notes.md) | What teams at Uber, Dropbox, LinkedIn and others learned, and what I changed |
| [Scope](docs/scope.md) | What I left out, and the repos I learned from |
| [Changelog](CHANGELOG.md) | What changed in each version |

---

## Changing a skill

[CLAUDE.md](CLAUDE.md) has the rules for this repo. The short version:

1. Fix something that went wrong for real. Good advice alone doesn't qualify.
2. Keep `SKILL.md` short, and give the reason for each rule.
3. Add a test, then run both of these:

```bash
python3 -m unittest discover -s tests
```

```bash
node --test skills/document-extraction/assets/verify-extraction.test.ts
```

---

[MIT license](LICENSE)
