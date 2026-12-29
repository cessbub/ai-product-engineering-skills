---
name: ai-approach
description: Choose how a feature should use AI, if at all, by settling AI vs. plain code, prompting vs. RAG vs. fine-tuning, agent vs. workflow, where a person decides, and which model gives enough quality for the cost and speed, including routing easy cases to a cheaper model. Use this for "should this be AI or just code", "do we need an agent", "should we fine-tune", "RAG or fine-tuning", "which model should we use", "it's too slow or too expensive", "can we use a smaller model", "model cascading", or "where do we need a human in the loop". For which business problem deserves AI use ai-opportunity-assessment, and for the design of the whole system use technical-design.
---

# AI approach

Choose the least powerful thing that does the job well enough. It'll be cheaper, faster and easier to fix.

Each step up, from code to a prompt to an agent, adds ways to fail that are harder to see. Take a step only when examples show that the one below isn't enough.

## 1. Look at one task and real examples

Write what goes in, what comes out, and what a wrong answer costs. Then look at 20 real cases. Many choices below become obvious once you've read them.

Split the work into small tasks first. "Handle refunds" is five tasks, and probably one of them needs a model.

## 2. AI or plain code

| Plain code when | A model when |
|---|---|
| You can write the rule in a sentence | People do it easily and can't explain how |
| It must be the same every time | A small difference in wording is fine |
| It's a sum, a date, a permission or a lookup | The input is messy text, a photo or speech |
| One mistake is too many | Mistakes can be caught, or cost little |

Most good features are both. The model reads, and code checks and decides: it pulls the amount from an email, and code compares it with the limit.

Watch for models doing sums, picking the current date, or deciding who may see what. Move those to code.

## 3. Prompting, RAG or fine-tuning

Ask what's missing when it fails.

| It fails because | Try | Why |
|---|---|---|
| The instructions are unclear | A better prompt, with two or three examples | Costs an hour, and fixes more than people expect |
| It doesn't know your facts, or they change | RAG, with `rag-architecture`, or send the whole document | Facts stay up to date and have a source |
| It knows what to do and still does it differently each time | A fixed output format, checks in code, more examples | Cheaper than training |
| A long prompt works and is too slow or costly at volume | Fine-tuning a smaller model | Training replaces the examples in the prompt |
| It must follow a style or a labelling scheme that examples can't pin down | Fine-tuning | It learns behaviour well |

Go in that order. Fine-tune only when all of these are true:

- Evals exist, and the best prompt you can write still falls short on them
- There are at least a few hundred good examples that you're allowed to use, checked by someone who knows
- The task will stay the same for months
- Someone will retrain it when the base model is retired

Fine-tuning is a poor way to teach facts. The model can still make things up, can't say where a fact came from, and can't forget one person's data on request.

## 4. Workflow or agent

In a workflow, your code decides the next step. In an agent, the model does.

| Level | Use it when |
|---|---|
| One call | One step does it |
| Fixed steps | You can draw the steps in advance |
| A router, then fixed steps | There are a few kinds of request, and each has its own steps |
| An agent with tools | Nobody can list the steps in advance, because each depends on what the last one found |

Most business processes can be drawn, so they're workflows.

Choose an agent only if someone can check the result, a mistake can be undone, and taking longer is fine. Mistakes add up: a step that's right 95% of the time, done ten times in a row, all goes well about 60% of the time.

If it's an agent, give it:

- few tools, each doing one thing, with the user's permissions and no more
- a limit on steps, time and money
- a clear "done", and a way to stop and ask
- a person's yes before anything is sent, paid or deleted
- a record of every step, so you can see where it went wrong

## 5. Where a person decides

| The mistake is | A person |
|---|---|
| Small and easy to undo | Reads a random sample each week |
| Annoying or costs some money | Sees only the doubtful cases, chosen by checks in code |
| Costly or public | Approves each one before it happens |
| About someone's health, job, rights, money or safety | Makes the decision, with AI only gathering or drafting |

Approving can turn into clicking yes. To keep it real:

- Show the source beside the suggestion, and what's unsure about it.
- Make "change" and "reject" as quick as "approve".
- Slip in cases with a known mistake, and tell people you do. If nobody catches them, the review isn't working.
- Count how often people change something. Near zero means it's very good or nobody's reading.
- Work out the hours. 400 cases a day at two minutes each is 13 hours.

Keep each correction. It's a new test case.

## 6. Quality, cost and speed

Set the lowest quality you can accept first, then a limit for waiting time. After that, take the cheapest setup that passes both. "The best model" isn't a requirement.

Run the same cases through two to four setups. Save one line for each case and setup, in the format in `references/format.md`, then run:

```bash
python3 <skill-folder>/scripts/compare_setups.py runs.jsonl --min-right 0.9 --max-p95 8
```

It shows how often each was right with a likely range, the cost of 1,000 cases, how long half and 95% of them take, and which setups lose on everything. It also says when the difference could be luck.

- Look up current models, prices and limits in the provider's docs. Don't use remembered ones.
- Before you pay for a bigger model, try the free gains: a shorter prompt, less text, a cached prefix, steps side by side, showing the answer as it's written.
- Count what mistakes cost. A model that saves 50 a month and causes two hours of repairs is dearer.
- Test again when a model is replaced. Fix the version by name where you can.

## 7. Send easy cases to a cheaper model

A cascade tries the small model first, and passes doubtful cases to a bigger one. It pays off when most cases are easy and you can tell which aren't.

The hard part is knowing when the small one is wrong. Use a check in code if there is one: the format is invalid, the quote isn't in the source, the total doesn't add up. A model's own "I'm sure" has to be tested before you trust it.

Add `"sure": true` or `false` to the small model's lines, then run:

```bash
python3 <skill-folder>/scripts/compare_setups.py runs.jsonl --cascade small,large
```

It works out what the pair would have scored and cost, how many cases move up, and how many wrong answers the small model was sure about. That last number decides it.

Doubtful cases take longer, since they wait for both. If more than about half move up, use the big one alone. A cascade also means two prompts to maintain, so skip it when the volume is small.

## Write it down

```markdown
# How [feature] uses AI

| Task | Done by | Why |
|---|---|---|

**Approach:** [prompt, RAG or fine-tuned], because [what failed without it]
**Who decides the next step:** [code or the model], because [reason]
**Where a person comes in:** [which cases, how many hours a week]
**Model:** [name and version], [right], [cost for 1,000], [95% within]. Measured on [n] cases, [date].
**Simpler option we tried:** [and its result]
**We'd change this if:** [what would have to happen]
```

## What to tell the user

The simplest setup that works, with the numbers that show it, and what you'd need to see before making it more complicated. If nothing has been measured, call it a suggestion and give the smallest test that would settle it.
