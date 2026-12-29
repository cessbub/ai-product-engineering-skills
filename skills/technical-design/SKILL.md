---
name: technical-design
description: Decide how to build something before building it, as a short design a person can approve and an engineer or AI agent can follow. Covers the options, the data, what happens when things fail, where AI belongs and where plain code does, what gets tested at which level, and how to release it and take it back. Use this for "how should we build this", "design the architecture", "write a technical design", "system design interview", "draw a C4 diagram", "write an ADR", "design the database schema", "design the API", "is this a 12-factor app", "which database or service should we use", "plan the tests", "review this design", or when a story is ready and the approach isn't. For what to build use prd-writer. For designing a document search, an extractor or a data bot in detail, use rag-architecture, document-extraction or data-question-assistant.
---

# Technical design

Make the decisions that are expensive to change, before the code makes them for you.

An AI agent will happily build the first design that comes to mind, and it will look finished. The cost shows up later: two records of the same thing, a permission check in the wrong place, no way back. An hour here is for those decisions. Everything else can be decided while building.

## 1. Check that it needs one

Write a design when it stores new data, crosses a boundary (another service, a payment, a model, someone else's system), touches permissions or personal data, or would be hard to undo. For anything smaller, say "no design needed" and build it.

If the user wants to talk a design through, such as for a whiteboard session or an interview, follow `references/system-design.md`. It has the order, rough sums and what people forget.

## 2. Collect what's fixed

Read the stories or tickets, `CLAUDE.md`, the code that's there and earlier decisions. Write down what can't change: the systems in use, the budget, the deadline, the law, the skills on the team. Then the numbers that shape the design: how many people, how much data, how often, how fast, and how bad an hour of downtime would be. If you don't know a number, give a range and say it's assumed.

Use what the project already has unless there's a reason not to. Each new service is one more thing to pay for, secure and be woken up by.

## 3. Ask the questions the stories raise

Look for these in the stories. Each brings questions that are painful to answer late.

| If a story has | Ask |
|---|---|
| Money or stock | What if it happens twice? Which number is the true one? |
| More than one person | Two at once? Who may see, change and undo? |
| Stages, such as draft and approved | What can move to what? What happens if it gets stuck? |
| Another system | What if it's slow, down, or says yes and then fails? |
| A list that grows | What does it look like with 100 times as many? |
| A deadline or schedule | Whose clock? What if the job didn't run? |
| Something deleted | Really deleted, or hidden? From backups and logs too? |
| A file or text from outside | How big, what kinds, and can it carry instructions? |
| A model's answer | Who checks it, what if it's wrong, and what if it's down? |

Answer what you can from the stories and the code. Ask the user the rest in one message, with your suggestion for each.

## 4. Draw the line between AI and code

For each step, choose the plainest thing that works.

- Plain code: rules, sums, dates, permissions, anything that must be the same every time
- A model: reading messy text or images, drafting, sorting by meaning
- A person: anything that costs someone money, health, rights or safety if it's wrong

`ai-approach` goes further: prompting, RAG or fine-tuning, workflow or agent, and which model.

Give the model as little as it needs. It gets no secrets, no permission to change data directly, and no say in who may see what. Its answer is checked by code before it's saved or shown.

## 5. Compare real options

Give two or three that a sensible person might choose, and include the most boring one. For each: how it works in two lines, what gets easier, what gets worse, what it costs to run, and how hard it is to leave. Then recommend one and say what would change your mind.

If one option is clearly right, say so in a sentence. Don't invent weak ones to make it look like a contest.

When a choice depends on something nobody knows, plan the smallest test that would show it, and do that first.

## 6. Write it down

Use `assets/technical-design.template.md`, and keep it to about two pages. It covers:

- The path of one real request from start to finish, with a diagram if it has more than three parts. `references/diagrams.md` shows how to draw it with the C4 model.
- The data: what's stored, what makes each record unique, who may see it, how long it's kept. `references/api-and-data.md` goes through data models, API contracts and changing them safely.
- What happens when each outside part fails
- What's tested, and where
- How it's released, watched and taken back. `references/cloud-ready.md` checks an app against the twelve factors.
- What it costs

Check facts about a service, such as limits, prices and regions, in its current documentation, and link to it.

## 7. Plan the tests with the design

Test each thing at the cheapest level that can catch it:

| Level | Catches | Good for |
|---|---|---|
| Small tests of one function | Wrong rules and sums | Every rule, with its edges |
| Tests with the real database | Duplicates, permissions, migrations | Anything saved |
| Tests with a stand-in for outside services | Timeouts, errors, odd replies | Every service you don't control |
| Evals | A model that's wrong or gets worse | Everything a model produces. A normal test can't, because the wording changes. |
| A few full journeys in a browser | Parts that don't fit together | The two or three paths that matter most |
| UAT with real people | The right thing built wrongly for them | Before launch |

Say which requirement each covers. If something can only be checked by hand, write down who does it and when.

## 8. Have someone challenge it

Ask: what would make this fail in the first week? What's the hardest thing to change later? What have we made more complicated than it needs to be? If you designed it in this conversation, a fresh agent or a colleague should ask these, with the design and the stories only.

Then get a yes from whoever owns the system before building. Record each big choice where the project keeps them. A line or two in `docs/product/decisions.md` is enough for most.

For a choice that's hard to undo and that someone will question in a year, write an architecture decision record from `assets/adr.template.md`. Keep one file for each, numbered, in `docs/decisions/`, and commit it with the code. Write down what gets harder as well as what gets easier. Once accepted, don't rewrite it. If the choice changes, add a new one that replaces it, because the old reasons are what people will look for.

## What to tell the user

The recommendation in one sentence, the choice that's hardest to undo, what you assumed, and what they need to decide. Then where the design is.

## Next

Build one thin path through the whole system first. `pipeline-review` and `pii-and-cost-check` test the design once it's real.
