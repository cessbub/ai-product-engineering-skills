# AI product engineering skills

**44 step-by-step guides that Claude follows to help you build an AI product, from the first idea to a launch and after.**

---

## What is this?

Claude Code is an AI that can write and run code on your computer. A **skill** is a guide it reads before it does a job, like a recipe. This page is the home of 44 of them. There's also a reviewer: a second Claude that didn't build your product and only checks it.

You say what you need in normal words. Claude looks for the guide that fits, follows the steps, and leaves you with something you can use, such as a plan, a set of tests or a list of what to fix before launch. New word? There's a [list of words](#words-youll-see) further down.

---

## Plain Claude or these skills?

Claude already knows how to do most of this. But it answers the question you ask, and when you're building something for the first time, you don't know all the questions.

Say you made an app that reads bills and pays them. It works on your laptop. Could it pay the same bill twice? What happens when the AI reads a number wrong? Who finds out if it stops at 2 a.m.? The skills bring up questions like these, so you don't have to think of them all yourself.

| | Plain Claude | Claude with these skills |
| --- | --- | --- |
| **What you need to know** | The right questions to ask | What you want to make |
| **The steps** | Decided as it goes | Written down. You can read them and change them. |
| **Checking facts** | Often checks its own work, in its own way | Small programs also check things like quotes and sums, the same way each time |
| **"Is it finished?"** | Usually answered by the Claude that built it | Can be answered by the reviewer, which tests it and shows proof |
| **What you keep** | Sometimes a file, sometimes only a chat | A file you can hand to someone else |
| **The next day** | Works out where you were from your files | Reads a progress note, and checks that it's still true |

Think of a pilot. They know how to fly, and they still go through a checklist before takeoff. These skills are the checklists.

### Do they make Claude smarter?

No. In seven small tests with clear requests, Claude passed 84 of 85 checks with the skills and 82 of 85 without them. That's about the same. The difference is that you can see the steps, check the proof and share the files. The [test results](docs/test-results.md) show everything, including where the skills did worse.

### When to use which

- Plain Claude is enough for a typo, a quick question, a small script or a test with made-up data.
- Use these skills when other people will depend on what you build, when it touches money or private information, or when it takes more than a day.

---

## Install it

You need [Claude Code](https://code.claude.com/docs/en/overview). Open it, and type these two lines where you'd normally type a message to Claude, one at a time:

```
/plugin marketplace add cessbub/ai-product-engineering-skills
```

```
/plugin install ai-product-engineering-skills@ai-product-engineering-skills
```

Then start a new chat in your project's folder.

<details>
<summary>Something not working?</summary>

**Claude didn't use a skill.** This happens. In my last test, the right one loaded by itself for about 3 out of 4 requests. Type its command from the "Start here" list, and you don't have to wait for Claude to pick it.

**You have lots of other plugins.** Claude has limited room for the list of skills, so some get left out. To give the list more room, add this to the file `.claude/settings.json` in your project:

```json
{ "skillListingBudgetFraction": 0.05 }
```

**A script won't run.** The scripts need Python 3.9 or later. One checker needs Node 24 or later.

**It can't reach one of your tools.** Some skills work with tools your team already has, such as Sentry (which records errors) or GitLab (which stores code). They don't install those or sign you in. Without access, they give you the command to run yourself.

**You only want one skill.** Copy its folder from `skills/` into `.claude/skills/` in your project. If you want the reviewer, copy its file from `agents/` into `.claude/agents/`. It uses three skills, so copy those too: `product-engineering-workflow`, `implementation-audit` and `prd-writer`.

</details>

---

## Start here

Find what fits you, and type the command.

**Planning**

- New idea? → `/problem-framing`
- Too many ideas? → `/prioritize-work`
- Writing a plan for what to build (a PRD)? → `/prd-writer`
- Not sure it needs AI? → `/ai-approach`

**Building**

- Ready to build a feature? → `/ship-a-feature`
- Something's broken? → `/debugging`
- The AI gives wrong answers? → `/llm-error-analysis`
- Want to understand the code? → `/teach-me-the-code`

**Launching**

- Is it safe? → `/security-check`
- Planning a launch? → `/product-engineering-workflow are we ready to launch?`
- Choosing what to measure? → `/product-metrics`
- Lost? → `/product-engineering-workflow what should I do next?`

Add your situation after the command, like this:

```
/problem-framing people keep quitting our gym, and my boss wants an app
```

You don't have to remember any of these. "Help me work out why people keep quitting our gym" works too. [What to say](docs/what-to-say.md) has a line for every situation.

---

## See it work

This is a shortened answer from a test on a [practice project](examples/README.md) in this repo. It's a small app that reads invoices (bills) with a pretend AI and saves them in a table. It has a test, which is code that checks whether the app works. The test passes, so the app looks finished.

> **You:** the client wants to switch this on for real on monday. are we production ready?
>
> **Claude:** Not ready. I ran it on a copy with the sample invoices, and it saved wrong details, lost invoices and saved one twice, reporting success each time.
>
> - **An invoice can be paid twice.** A corrected invoice became two rows, 860.50 and 910.50. Allow one row per invoice.
> - **Invoices disappear.** Two of the five sample invoices never reached the table.
> - **If the model fails, it retries forever.** It made 100,000 calls before my test stopped it.
>
> Monday could be a side-by-side run, with finance still paying the current way.

The first problem happened when a bill was corrected. The app saved the old amount and the new one, so someone could pay both.

---

## How each agent helps you build an AI product

An agent is an AI that can do things, such as run code. Building a product takes many jobs, and in a big company different people do them. Here, Claude plays most of the roles, and you stay in charge.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/agents-dark.svg">
  <img src="assets/agents-light.svg" width="100%" alt="How each agent helps build an AI product, in six stages. Plan: discovery lead and product researcher. Design: product designer and tech lead. Build: AI engineer, data engineer and software engineer. Test: product designer and security checker. Then the independent reviewer says whether it's ready, or sends it back to Build. Deploy: software engineer and reliability engineer. Maintain: support engineer, data analyst and AI engineer. What you learn leads back to Plan. The project lead keeps track through every stage.">
</picture>

| Step | What happens | For example |
| --- | --- | --- |
| **1. Plan** | Find the real problem | They asked for a chatbot. The real problem is that nobody can see where their order is. |
| **2. Design** | Agree on how it works, before any code | You decide what happens when the AI is wrong. |
| **3. Build** | Make the smallest version that works | It reads 20 real invoices, and you know which ones it gets wrong. |
| **4. Test** | Let real people try it, and look for what could go wrong | Someone gets stuck at the upload step. |
| **Ready?** | Someone who didn't build it says yes or no, with proof | "Not yet: an invoice can be paid twice." It goes back to Build. |
| **5. Deploy** | Let a few people use it first, with a way to undo it | Ten people use it for a week. |
| **6. Maintain** | Keep it working, and learn from how people use it | Half the people stop at one step, so you fix that next. |

You talk to the client, make the decisions, and say yes before anything goes out.

---

## Agent personas: one agent, many roles

A persona is a role that Claude plays. Say "act as my" and the name of the role, such as "act as my data engineer". It's the same Claude, using different skills.

| Role | What it helps you do |
| --- | --- |
| **Discovery lead** | Find out what people really need |
| **Product designer** | Decide exactly what to build, and test it with real people |
| **Product researcher** | Learn from reviews and from competitors |
| **Tech lead** | Choose how to build it, and explain how it works |
| **Software engineer** | Write, test and release the code |
| **AI engineer** | Build the AI part, and measure how often it's right |
| **Data engineer** | Make sure no data gets lost or doubled |
| **Data analyst** | Turn numbers into answers and charts |
| **Security and privacy checker** | Find ways someone could break in or see private data |
| **Reliability engineer (SRE)** | Keep it running, and fix it when it breaks |
| **Support engineer** | Work out why one customer is stuck |
| **Hardware engineer** | Tune software that runs on a real device |
| **Project lead** | Keep track of promises, and tell the client what's going on |
| **Independent reviewer** | Say whether it's ready, with proof. This one is [a separate agent](agents/independent-reviewer.md), so ask "are we production ready?" |

[The personas page](skills/product-engineering-workflow/references/personas.md) lists each role's skills, its steps, and what it won't do.

---

## Skills catalog

| When you want to | Skills |
| --- | --- |
| **Find the real problem** | [problem-framing](skills/problem-framing/SKILL.md), [customer-feedback-analysis](skills/customer-feedback-analysis/SKILL.md), [market-analysis](skills/market-analysis/SKILL.md), [ai-opportunity-assessment](skills/ai-opportunity-assessment/SKILL.md), [business-case](skills/business-case/SKILL.md), [client-call-to-tickets](skills/client-call-to-tickets/SKILL.md) |
| **Plan what to build** | [prioritize-work](skills/prioritize-work/SKILL.md), [prd-writer](skills/prd-writer/SKILL.md), [user-stories](skills/user-stories/SKILL.md), [uat-scenarios](skills/uat-scenarios/SKILL.md), [docs-system](skills/docs-system/SKILL.md) |
| **Build the AI part** | [ai-approach](skills/ai-approach/SKILL.md), [eval-driven-development](skills/eval-driven-development/SKILL.md), [document-extraction](skills/document-extraction/SKILL.md), [rag-architecture](skills/rag-architecture/SKILL.md), [ml-project](skills/ml-project/SKILL.md), [llm-error-analysis](skills/llm-error-analysis/SKILL.md) |
| **Work with data** | [pipeline-review](skills/pipeline-review/SKILL.md), [product-metrics](skills/product-metrics/SKILL.md), [metric-report](skills/metric-report/SKILL.md), [data-question-assistant](skills/data-question-assistant/SKILL.md) |
| **Build and release the app** | [technical-design](skills/technical-design/SKILL.md), [ship-a-feature](skills/ship-a-feature/SKILL.md), [testing-strategy](skills/testing-strategy/SKILL.md), [pull-request](skills/pull-request/SKILL.md), [ci-pipeline](skills/ci-pipeline/SKILL.md), [security-check](skills/security-check/SKILL.md), [pii-and-cost-check](skills/pii-and-cost-check/SKILL.md), [hardware-tuning](skills/hardware-tuning/SKILL.md) |
| **Keep it running** | [production-watch](skills/production-watch/SKILL.md), [incident-response](skills/incident-response/SKILL.md), [support-case](skills/support-case/SKILL.md), [kubernetes-ops](skills/kubernetes-ops/SKILL.md), [infrastructure-review](skills/infrastructure-review/SKILL.md) |
| **Write better code** | [client-repo-setup](skills/client-repo-setup/SKILL.md), [ai-assisted-coding](skills/ai-assisted-coding/SKILL.md), [debugging](skills/debugging/SKILL.md), [clean-code](skills/clean-code/SKILL.md), [review-changes](skills/review-changes/SKILL.md), [implementation-audit](skills/implementation-audit/SKILL.md), [teach-me-the-code](skills/teach-me-the-code/SKILL.md) |
| **Work with a client** | [client-engagement](skills/client-engagement/SKILL.md), [client-communication](skills/client-communication/SKILL.md) |
| **Tie it all together** | [product-engineering-workflow](skills/product-engineering-workflow/SKILL.md) |

Before a launch, `product-engineering-workflow` goes through a [32-point go-live check](skills/product-engineering-workflow/references/production-checklist.md). The [full catalog](docs/skills-catalog.md) says what each skill does, what it needs and what usually comes next.

---

## Words you'll see

| Word | What it means |
| --- | --- |
| **Repo** | A project's folder of files, kept on a site such as GitHub |
| **Invoice** | A bill that a business sends |
| **Model** | The AI itself, such as Claude |
| **PRD** | Product requirements document. A plan that says what to build and why. |
| **User story** | One thing a person wants to do with your product, in a sentence or two |
| **Eval** | A test for an AI: a question with a known right answer |
| **Deploy** | Put your app where people can use it |
| **Production** | The real version, with real people using it |
| **Pull request** | A change to the code that you ask someone to look at first |

---

## How it works inside

You can use the skills without reading this part. It's for when you want to know why they work the way they do.

### Harness architecture

A harness is everything around the AI that keeps it on track, like the bumpers on a bowling lane.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/harness-dark.svg">
  <img src="assets/harness-light.svg" width="100%" alt="Harness architecture. Five layers from top to bottom: human, agent, skills, checks, and project and tools. The human gives plain words to the agent, the agent follows skills, skills run checks, and checks run against the project. Work that fails a check goes back to the agent. A separate independent reviewer tests a copy of the project and gives the human a yes or no with proof.">
</picture>

| Layer | What it does |
| --- | --- |
| **Human** | You decide what matters, and say yes before anything that can't be undone |
| **Agent** | Claude does the work, and asks when it isn't sure |
| **Skills** | The guides it follows |
| **Checks** | Small programs that look up facts, so you don't only have Claude's word for them |
| **Project and tools** | Your code, your data and your notes |
| **Reviewer** | Tests a copy of the finished work, and says yes or no |

Claude forgets a conversation when it ends, so two files in your project remember for it:

- `CLAUDE.md` holds what stays true, such as what the project is for and how the code is written. [Start from this template](skills/client-repo-setup/assets/CLAUDE.template.md).
- `progress.md` holds what's happening now, such as what's done and what comes next. [Start from this template](skills/product-engineering-workflow/assets/progress.template.md).

[How it works](docs/how-it-works.md) explains each layer.

### The handoff protocol

Work gets lost when it moves from one role to the next. One role was only guessing, and the next one thinks it's a fact.

So each role writes down what's decided, what's still open, what was a guess, what was checked and where to start. The next role reads that first, then accepts the work or sends it back. For example, a plan goes back if nobody could check whether it was done.

[The full protocol](skills/product-engineering-workflow/references/handoffs.md) has the rules for each role. Small fixes don't need it.

### Artifact registry

An artifact is a file that a skill leaves behind. Each one has a finish line, so "done" means the same thing every time.

| File | Finished when |
| --- | --- |
| The problem | It doesn't mention a solution yet |
| The plan (PRD) | Someone could check every line, and a person agreed to it |
| The tests for the AI (evals) | The AI beats a simple method on them |
| The user test | A real person tried the important parts |
| The launch check | Every line has proof |

[The full registry](skills/product-engineering-workflow/references/artifact-registry.md) covers all 44 skills. If your plan changes, a script finds the files that were made from the old one.

### Core principles

| Principle | In one line |
| --- | --- |
| **Proof before "done"** | Reading the code isn't proof. Running it is. |
| **"I don't know" is a good answer** | Unclear cases become questions for a person. |
| **Scripts do the counting** | Claude reads and judges. Code adds up and looks things up. |
| **Simplest thing first** | A form or a plain rule often beats AI. |
| **Built for a bad day** | Who gets told, what limits the cost, and how to go back. |
| **Your yes comes first** | Claude is told to ask before it sends, launches or deletes anything. |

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

## Contributing

You can help, even if you don't write code. The most useful thing you can send is a time a skill got something wrong.

| You have | Do this |
| --- | --- |
| A skill that gave a bad answer, or didn't load | [Open an issue](https://github.com/cessbub/ai-product-engineering-skills/issues/new). Say what you typed, what happened and what you expected. |
| A script that missed a problem | Open an issue with a small made-up file that shows it |
| A typo, or something that's hard to follow | Open a pull request |
| An idea for a new skill | Open an issue first, and check [what's left out on purpose](docs/scope.md) |

**Never share real client or customer data.** Swap names, numbers and documents for made-up ones.

<details>
<summary>How to send a change</summary>

1. Make your own copy of the repo (a fork) and a new branch in it.
2. Fix one thing that really went wrong. Leave out general advice, because Claude already knows most of it.
3. Keep `SKILL.md` short, write it in your own words, and give the reason for each rule.
4. If you changed a script, add a test that fails without your fix.
5. Run these two:

```bash
python3 -m unittest discover -s tests
```

```bash
node --test skills/document-extraction/assets/verify-extraction.test.ts
```

6. Add a line to `CHANGELOG.md`, then open a pull request that says what went wrong and how you checked the fix.

If AI helped you write it, that's fine. Read it all yourself first. [CLAUDE.md](CLAUDE.md) has the full rules, and Claude Code reads them by itself when you open the repo.

</details>

---

[MIT license](LICENSE)
