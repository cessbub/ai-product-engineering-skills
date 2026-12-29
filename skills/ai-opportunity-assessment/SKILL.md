---
name: ai-opportunity-assessment
description: Use this when a business asks where AI would help, what to automate, or for an AI strategy. Works from interview notes or a list of ideas, and picks one pilot.
---

# AI opportunity assessment

Find the work that costs a business the most, then decide what fixes it. Sometimes the answer is AI. Often it's a form, a rule, or stopping a task nobody needs.

Clients tend to arrive with a solution, such as a chatbot or an agent. Start from the work instead, because an impressive demo on a task that takes ten minutes a week changes nothing.

## When to use this

Use this when a client or team asks "where should we use AI", "what can we automate", "give us an AI strategy", "is this a good use case for AI", "should we build a chatbot", or when someone has interview notes, a process description or a list of AI ideas and needs to choose. Scores each idea on time saved, readiness and the cost of mistakes, using numbers with sources. Not for writing up a project already chosen (use prd-writer or business-case) or for turning one call into tickets (use client-call-to-tickets).

## 1. Learn how the work happens now

Use interview notes, tickets, reports, screen recordings or a walk through the process. For each task, write down who does it, how often, how long it takes, what goes wrong and what a mistake costs.

Mark where each number came from:

- `measured`: from a system, a report or a timed sample
- `said`: someone told you
- `guess`: you worked it out

Most first numbers are `said`. People overestimate annoying tasks and forget the small ones, so ask for a report or time ten real cases before anyone spends money on the answer.

Talk to the people who do the work as well as the people who pay for it. They describe different processes. When two people give different numbers, keep both, because the recommendation may depend on who's right. Put the second one in `other_view` and make measuring it the first job.

If you come across something harmful happening now, such as urgent cases waiting, tell the user straight away. It shouldn't wait for the presentation.

## 2. List the candidates

Take them from the pain you found. Add the client's own ideas, even weak ones, so they get an answer with a reason.

## 3. Pick the simplest fix for each

Go down this list and stop at the first one that works:

1. `stop`: nobody uses the output
2. `process`: change a form, an order of steps, or who does it
3. `rules`: ordinary code, a formula, or a feature in a tool they already pay for
4. `buy`: a product that already does this
5. `ai`: reading messy text, images or speech, drafting, sorting by meaning, or answering from documents

A bought product that uses AI still sends data out and still makes mistakes, so mark it `"uses_ai": true` and check it like any other AI idea.

AI earns its place when the input is messy and the rules can't be written down. If you can write the rule in a sentence, write the rule. Once an idea is chosen, `ai-approach` settles what kind of AI it needs.

## 4. Check that AI is ready to work here

Answer `yes`, `no` or `unknown` to each:

| Question | Why it decides things |
|---|---|
| `data_available`: can we get real examples of the input, with right answers? | Without them, nobody can tell if it works |
| `allowed`: do law, contracts and policy permit it? | Ask their compliance person. Don't decide it yourself. |
| `checkable`: can someone tell a good result from a bad one? | If experts disagree on the answer, so will the evals |
| `mistakes_caught`: will a person or a check catch a wrong result before it does harm? | The model will be wrong sometimes |
| `owner`: will a named person own it after launch? | Without one, it breaks quietly and stays broken |

One `no` means not now. An `unknown` means find out first, and finding out is usually cheap.

Some decisions shouldn't be automated even with five yeses: hiring, firing, credit, medical treatment, legal rights, anything about a child's safety. AI can gather and draft there. A person decides, with enough time and information to disagree.

## 5. Work out what it's worth

Save everything to `opportunities.json`, in the format in `references/format.md`. Then run:

```bash
python3 <skill-folder>/scripts/assess.py opportunities.json --md assessment-tables.md
```

The script works out the hours saved each month as a low and a high figure, takes away the time people spend checking the results, sorts by the low figure, and refuses numbers with no source. Low and high matter: if the low end isn't worth it, the case depends on luck.

Hours saved aren't money saved unless someone does something with them. Ask what the team would do with the time. Speed, fewer mistakes and work that isn't happening today can be worth more than hours, so write those down in words. The script sorts by hours alone, so don't take its order as your recommendation.

Don't invent a return on investment. If the client wants money figures, use their own cost per hour and add what it takes to build and run.

## 6. Recommend where to start

The first thing to do can be a fix without AI, and it often is. Recommend that plainly, then name the AI pilot. If no AI idea is ready, say which one is closest and what it's waiting for.

For the pilot, choose one that's useful at the low estimate, ready on all five questions, and small enough to test in weeks. A dull task with plenty of examples makes a better first pilot than the exciting one.

Before anyone builds, test the risky part on about 20 real examples, by hand, in a chat window if the data is allowed there. An afternoon can show that an idea won't work.

Write the pilot down with:

- the number it should change, and today's value, measured before anything is built. It's hard to get afterwards, and without it nobody can say if this worked.
- the result that means carry on, and the result that means stop
- who uses it, who checks it, and for how long
- what happens on a day it doesn't work

Set the stop line before starting. Afterwards everyone finds a reason to continue.

## 7. Say what running it takes

A pilot that works creates a system someone has to run. For the recommended one, name the owner, the systems it connects to and whether each has an API or an export, how mistakes get noticed, the likely running costs to measure, and what the team does if it's switched off. If the client can't support that, recommend something smaller.

## Report

The script writes the tables. Write `assessment.md` yourself, for someone who will read one page:

```markdown
# Where AI fits at [client]

**Start with:** [the pilot, in one sentence, and why this one]
**Find out first:** [the one or two answers that could change this]
**Don't build:** [what they asked for that you'd advise against, and the reason]

## Fix now, no AI needed
[Each quick fix, who does it, what to check first]

## The pilot
[What it does, today's number, carry on if, stop if, who, how long]

## What it takes to run
```

People tell you things in private. Leave out who said what when it could hurt them, make the point in neutral words, and tell the user in chat. `opportunities.json` holds your raw evidence, so it isn't for the client.

Be plain about ideas you turned down, including the client's favourite. Give the reason and what would change your mind.

If a number the recommendation rests on is `said` or `guess`, say so in the first section, with how to check it.
