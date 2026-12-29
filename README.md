# AI product engineering skills

**Nineteen skills and one reviewer that help one person build AI products with Claude Code, from the first client call to something safe to run.**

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

| When this happens | Say this | What you get |
| --- | --- | --- |
| You open the project and forgot where you were | "Continue where we left off" | What's true, what changed since, and the next step done |
| A client call just ended | "Turn this call into tickets" | Tickets with quotes from the call, questions still open, a recap to send |
| Reviews and support tickets are piling up | "What are customers complaining about?" | The real problems, how many people have each, and what to do |
| A client asks what AI could do for them | "Where would AI help here?" | One pilot to start with, and what not to build |
| You have an idea and need to agree on it | "Turn these notes into a PRD" | Requirements anyone can check, and the questions still open |
| It's time to build | "Break this PRD into user stories" | Stories with criteria, including the moments people forget |
| You aren't sure how to build it | "How should we build this?" | A two-page design with real options and a test plan |
| You start or inherit a repo | "Set this repo up for Claude Code" | A `CLAUDE.md` that matches the code, and safe permissions |
| Someone is typing numbers out of PDFs | "Pull these fields out of the invoices" | An extractor that shows its source and admits what it can't find |
| People keep asking what's in the documents | "Build a chat over our policies" | Answers with sources, only from what each person may see |
| People keep asking for numbers | "Let managers ask our database questions" | Agreed definitions, and answers tested against the right number |
| The AI gives bad answers | "Why does it keep getting this wrong?" | The causes, what to fix first, and tests so it stays fixed |
| An import ran twice, or lost rows | "Can I rerun this safely?" | Where data gets lost or doubled, with proof |
| Someone says it's finished | "Did we build what the spec says?" | Each requirement checked, with proof |
| You want real people to try it first | "Write UAT scenarios" | Everyday situations to test, who to invite, and how to run it |
| Nobody can find anything in the docs | "Set up our docs" | A small set of linked pages, and what's missing |
| Real customer data is coming | "Where does their data go, and what will it cost?" | A map of the data, a fix list, cost and waiting time |
| Launch is on Monday | "Are we production ready?" | Yes or no, and what's blocking it |
| It broke in production | "Users are getting wrong answers" | The harm stopped first, then the cause, the repair and what to change |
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
| **AI engineer** | `document-extraction` or `rag-architecture` + `llm-error-analysis` | Simplest version → read the failures → fix one thing → compare | "Act as my AI engineer" |
| **Data engineer** | `pipeline-review` + `data-question-assistant` | Trace the data → run it twice → break it on purpose → fix in a safe order | "Act as my data engineer" |
| **Privacy and cost checker** | `pii-and-cost-check` | Map the data → scan for leaks → measure cost and speed → fix list | "Act as my privacy checker" |
| **Tech lead** | `client-repo-setup` + `technical-design` + `implementation-audit` + `incident-response` + `teach-me-the-code` | Set up the repo → design the hard parts → compare with the spec → take charge when it breaks | "Act as my tech lead" |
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

Eighteen skills in six areas, plus one that ties them together.

### Product discovery

| Skill | What it does |
| --- | --- |
| [customer-feedback-analysis](skills/customer-feedback-analysis/SKILL.md) | Finds the real problems in reviews, tickets and surveys, counted by person |
| [ai-opportunity-assessment](skills/ai-opportunity-assessment/SKILL.md) | Finds where AI would help a business, where it wouldn't, and one pilot to start with |
| [client-call-to-tickets](skills/client-call-to-tickets/SKILL.md) | Turns a messy call into tickets, open questions and a recap |

### Product design

| Skill | What it does |
| --- | --- |
| [prd-writer](skills/prd-writer/SKILL.md) | Writes a PRD where every requirement can be checked and has a source |
| [user-stories](skills/user-stories/SKILL.md) | Writes stories with acceptance criteria, including the moments people forget |
| [uat-scenarios](skills/uat-scenarios/SKILL.md) | Plans tests from the user's side, for real people in real situations |
| [docs-system](skills/docs-system/SKILL.md) | Connects requirements, stories and tests, and finds the gaps |

### AI engineering

| Skill | What it does |
| --- | --- |
| [document-extraction](skills/document-extraction/SKILL.md) | Pulls fields out of documents, with a source for each value |
| [rag-architecture](skills/rag-architecture/SKILL.md) | Answers questions from documents, with access rules and a tested search |
| [llm-error-analysis](skills/llm-error-analysis/SKILL.md) | Reads real AI outputs to find why they fail, and turns failures into tests |

### Data engineering

| Skill | What it does |
| --- | --- |
| [pipeline-review](skills/pipeline-review/SKILL.md) | Finds where an import or sync can lose, repeat or corrupt data |
| [data-question-assistant](skills/data-question-assistant/SKILL.md) | Lets people ask a database questions and get the right number |

### Software engineering

| Skill | What it does |
| --- | --- |
| [technical-design](skills/technical-design/SKILL.md) | Decides how to build something, before the code decides for you |
| [incident-response](skills/incident-response/SKILL.md) | Stops the harm, finds the cause, repairs the data and learns from it |
| [pii-and-cost-check](skills/pii-and-cost-check/SKILL.md) | Maps where personal data goes, and measures cost and waiting time |

### Development quality

| Skill | What it does |
| --- | --- |
| [client-repo-setup](skills/client-repo-setup/SKILL.md) | Writes a `CLAUDE.md` that matches the code, and sets safe permissions |
| [implementation-audit](skills/implementation-audit/SKILL.md) | Compares what was built with what was asked for |
| [teach-me-the-code](skills/teach-me-the-code/SKILL.md) | Walks you through code and quizzes you on it |

### All of them

| Skill | What it does |
| --- | --- |
| [product-engineering-workflow](skills/product-engineering-workflow/SKILL.md) | Picks the next step, saves progress, and runs the [31-point go-live check](skills/product-engineering-workflow/references/production-checklist.md) |

The [full catalog](docs/skills-catalog.md) adds what each skill needs, which files it leaves behind and what usually comes next.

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

Python 3.9 or later for the scripts. One checker is written in TypeScript and needs Node 24 or later. There's nothing else to install.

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
