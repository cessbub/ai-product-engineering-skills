# AI product engineering skills

**32 skills and one reviewer that help one person build AI products with Claude Code, from the first client call to something safe to run.**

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

## How it helps day to day

### Deciding what to build

| When this happens | Say this | What you get |
| --- | --- | --- |
| Reviews and support tickets are piling up | "What are customers complaining about?" | The real problems, how many people have each, and what to do |
| You need to know what else people could use | "How do we compare with our competitors?" | What to match, where you could win, what to leave alone |
| A client asks what AI could do for them | "Where would AI help here?" | One pilot to start with, and what not to build |
| A client call just ended | "Turn this call into tickets" | Tickets with quotes from the call, questions still open, a recap to send |
| You have an idea and need to agree on it | "Turn these notes into a PRD" | Requirements anyone can check, and the questions still open |
| It's time to build | "Break this PRD into user stories" | Stories with criteria, including the moments people forget |

### Building it

| When this happens | Say this | What you get |
| --- | --- | --- |
| You start or inherit a repo | "Set this repo up for Claude Code" | A `CLAUDE.md` that matches the code, and safe permissions |
| You aren't sure how to build it | "How should we build this?" | A two-page design with real options and a test plan |
| A story is ready to become real | "Build this feature end to end" | Nine steps from requirement to live, fewer for a small change |
| Someone is typing numbers out of PDFs | "Pull these fields out of the invoices" | An extractor that shows its source and admits what it can't find |
| People keep asking what's in the documents | "Build a chat over our policies" | Answers with sources, only from what each person may see |
| People keep asking for numbers | "Let managers ask our database questions" | Agreed definitions, and answers tested against the right number |
| Settings on a real device need tuning | "Tune this until it passes" | One measured change at a time, with a log and safe limits |

### Checking and releasing it

| When this happens | Say this | What you get |
| --- | --- | --- |
| You don't know what to test | "What should we test?" | The riskiest gaps first, and how to test the AI parts |
| You want a second look before merging | "Review this diff before I merge" | What would break, for whom, and the smallest fix |
| The work is done, and not merged | "Open a PR for this" | A clear description, and help until it can be merged |
| Checks are still done by hand | "Set up CI" | Automatic tests and releases, with a way back |
| You're about to install something, or go live | "Is this secure?" | How it could be misused, with proof |
| Someone says it's finished | "Did we build what the spec says?" | Each requirement checked, with proof |
| You want real people to try it first | "Write UAT scenarios" | Everyday situations to test, who to invite, and how to run it |
| Real customer data is coming | "Where does their data go, and what will it cost?" | A map of the data, a fix list, cost and waiting time |
| Launch is on Monday | "Are we production ready?" | Yes or no, and what's blocking it |

### Running it

| When this happens | Say this | What you get |
| --- | --- | --- |
| You'd like to hear about problems before customers do | "What should we alert on?" | A few alerts someone will act on |
| It broke in production | "Users are getting wrong answers" | The harm stopped first, then the cause, the repair and what to change |
| One customer is stuck | "Look into this ticket" | The cause, a reply to send, and a note for engineering |
| Someone wants last week's numbers | "Show me last week's active users" | A checked number, one chart and a short report |
| The AI gives bad answers | "Why does it keep getting this wrong?" | The causes, what to fix first, and tests so it stays fixed |
| An import ran twice, or lost rows | "Can I rerun this safely?" | Where data gets lost or doubled, with proof |
| A pod won't start | "Why is this pod crashing?" | The cause with evidence, and a command for you to approve |
| Someone is about to change the servers | "Is this Terraform plan safe to apply?" | What would be deleted, opened up or wasted |

### Keeping track

| When this happens | Say this | What you get |
| --- | --- | --- |
| You open the project and forgot where you were | "Continue where we left off" | What's true, what changed since, and the next step done |
| Nobody can find anything in the docs | "Set up our docs" | A small set of linked pages, and what's missing |
| You have to present or debug it yourself | "Teach me this code and quiz me" | A walk through the code, and notes on what you can explain |
| You're done for the day | "Wrap up for today" | A short progress file, so tomorrow starts here |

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
| **Discovery lead** | `customer-feedback-analysis` + `ai-opportunity-assessment` + `client-call-to-tickets` | Calls and feedback → the real problems → what's worth building → recap | "Act as my discovery lead" |
| **Product designer** | `prd-writer` + `user-stories` + `uat-scenarios` + `docs-system` | Problem → PRD → journey → stories → test scenarios → real people try it | "Act as my product designer" |
| **Product researcher** | `customer-feedback-analysis` + `market-analysis` + `user-stories` | Collect feedback → find what hurts → compare with competitors → trend report | "Act as my product researcher" |
| **Software engineer** | `ship-a-feature` + `testing-strategy` + `review-changes` + `pull-request` + `ci-pipeline` | Requirement → design → code → test → pull request → release | "Act as my software engineer" |
| **AI engineer** | `document-extraction` or `rag-architecture` + `llm-error-analysis` | Simplest version → read the failures → fix one thing → compare | "Act as my AI engineer" |
| **Data engineer** | `pipeline-review` + `data-question-assistant` | Trace the data → run it twice → break it on purpose → fix in a safe order | "Act as my data engineer" |
| **Data analyst** | `metric-report` + `data-question-assistant` | "Last week's active users" → find the table → SQL → chart → report | "Act as my data analyst" |
| **Reliability engineer (SRE)** | `production-watch` + `incident-response` + `kubernetes-ops` + `infrastructure-review` | Alert → how bad is it → root cause → fix → tell people | "Act as my SRE" |
| **Support engineer** | `support-case` + `customer-feedback-analysis` | Device offline → search the logs → root cause → diagnosis → update the ticket | "Act as my support engineer" |
| **Hardware engineer** | `hardware-tuning` + `ci-pipeline` + `testing-strategy` | Tune → flash → measure → analyse → repeat until it passes | "Act as my hardware engineer" |
| **Security and privacy checker** | `security-check` + `pii-and-cost-check` | List what's worth stealing → try to reach it → map the data → measure cost → fix list | "Act as my security checker" |
| **Tech lead** | `client-repo-setup` + `technical-design` + `implementation-audit` + `teach-me-the-code` | Set up the repo → design the hard parts → compare with the spec → explain it | "Act as my tech lead" |
| **Project lead** | `product-engineering-workflow` | Where are we → what was skipped → one next step → wrap up | "Act as my project lead" |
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

31 skills in seven areas, plus one that ties them together. The [full catalog](docs/skills-catalog.md) says what each one does, what it needs, which files it leaves behind and what usually comes next.

| Area | Skills |
| --- | --- |
| **Product discovery** | [customer-feedback-analysis](skills/customer-feedback-analysis/SKILL.md), [market-analysis](skills/market-analysis/SKILL.md), [ai-opportunity-assessment](skills/ai-opportunity-assessment/SKILL.md), [client-call-to-tickets](skills/client-call-to-tickets/SKILL.md) |
| **Product design** | [prd-writer](skills/prd-writer/SKILL.md), [user-stories](skills/user-stories/SKILL.md), [uat-scenarios](skills/uat-scenarios/SKILL.md), [docs-system](skills/docs-system/SKILL.md) |
| **AI engineering** | [document-extraction](skills/document-extraction/SKILL.md), [rag-architecture](skills/rag-architecture/SKILL.md), [llm-error-analysis](skills/llm-error-analysis/SKILL.md) |
| **Data engineering** | [pipeline-review](skills/pipeline-review/SKILL.md), [metric-report](skills/metric-report/SKILL.md), [data-question-assistant](skills/data-question-assistant/SKILL.md) |
| **Software engineering** | [technical-design](skills/technical-design/SKILL.md), [ship-a-feature](skills/ship-a-feature/SKILL.md), [testing-strategy](skills/testing-strategy/SKILL.md), [pull-request](skills/pull-request/SKILL.md), [ci-pipeline](skills/ci-pipeline/SKILL.md), [security-check](skills/security-check/SKILL.md), [pii-and-cost-check](skills/pii-and-cost-check/SKILL.md), [hardware-tuning](skills/hardware-tuning/SKILL.md) |
| **Operations** | [production-watch](skills/production-watch/SKILL.md), [incident-response](skills/incident-response/SKILL.md), [support-case](skills/support-case/SKILL.md), [kubernetes-ops](skills/kubernetes-ops/SKILL.md), [infrastructure-review](skills/infrastructure-review/SKILL.md) |
| **Development quality** | [client-repo-setup](skills/client-repo-setup/SKILL.md), [review-changes](skills/review-changes/SKILL.md), [implementation-audit](skills/implementation-audit/SKILL.md), [teach-me-the-code](skills/teach-me-the-code/SKILL.md) |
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

Start a new session, open a project, and say one of the lines from the everyday table. Not sure which? Ask "what should I do next on this project?" If Claude doesn't pick up a skill, name it: "use pipeline-review on this".

### One skill only

Copy its folder from `skills/` into `.claude/skills/` in your project. The reviewer goes in `.claude/agents/`.

### What you need

Python 3.9 or later for the scripts. One checker is written in TypeScript and needs Node 24 or later. Some skills work with tools your team already has, such as Sentry, Grafana, GitLab, Terraform or a Kubernetes cluster. They don't install those or sign you in, and when there's no access they give you the command to run.

---

## Read more

| Page | What's in it |
| --- | --- |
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

## About

Made by [Cess](https://princessventures.com) in Manila, with Claude Code. The structure of this page follows [enterprise-harness-engineering](https://github.com/addxai/enterprise-harness-engineering), which explains the same idea for a whole company.

[MIT license](LICENSE)
