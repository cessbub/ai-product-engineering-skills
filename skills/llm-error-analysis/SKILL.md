---
name: llm-error-analysis
description: Use this when an AI feature, chatbot or extractor already gives wrong or bad answers and someone wants to know why, what to fix first, or if an LLM judge can be trusted.
---

# LLM error analysis

Find out why an LLM feature fails by reading what it produced, then leave behind evals that catch the same failures next time.

People skip the reading. They tweak the prompt after one complaint, or pick metrics like "helpfulness" before knowing how the thing breaks. Both waste time, because real data often fails in ways nobody guessed. Read first, name the failures from what you saw, count them, then fix.

## When to use this

Use this whenever someone has AI outputs, logs, traces or complaints and wants to know why the results are bad, even if they never say "error analysis". Triggers include "why does the AI keep getting this wrong", "the extractor is unreliable", "look through these outputs", "what should we fix first", "build evals from these failures", "did the new prompt make it better", "is our LLM judge any good", and any request to improve a prompt when real outputs exist to read first. Covers document extraction, classification, RAG, summarising, chatbots and agents. Not for writing an eval plan before anything has run (use eval-driven-development) or for debugging ordinary code with no model in it.

## What you need

- Outputs with their inputs. 30 to 50 is a good first batch (a rule of thumb). An output without its input can't be judged.
- The prompt and the steps around it, such as parsing, retrieval, tool calls, post-processing. Many "model errors" start before the model.
- A way to know what's correct: expected answers, a spec, or someone who knows the work.

Work with what exists and list what's missing in the report. If there are no outputs yet, stop and say so; offer to run real inputs through the feature. Never invent failures to analyse.

Client data often holds names, IDs, health or bank details. Before copying any of it into a report or eval file, replace personal details with realistic fakes that keep the same format, since the format is often what broke. Keep the original files where they are.

## Workflow

Write everything to an `error-analysis/` folder beside the data, unless the project already has a place for evals.

### 1. Sort the sample by how it was collected

Mark each case `random` (picked without looking at quality) or `targeted` (complaints, low scores, edge cases someone chose).

Only random cases can tell you how often the feature fails. Complaints are failures by definition, so mixing them in inflates the rate and pushes up whatever customers happen to notice. Targeted cases are still useful for finding failure types. If nobody knows how the cases were picked, mark them `targeted` and report no failure rate.

### 2. Read every case and write a note

For each case, compare the output with the input itself. Record:

- `verdict`: `pass`, `fail` or `unsure`
- `note`: one plain sentence on the first thing that went wrong, naming the evidence. "Returned 2026-03-04, but the invoice says 03/04/2026 and is due 15/04/2026, so it is day-first." Write what you saw. Guesses about why come in step 4.

Don't pick categories yet. Categories chosen early make you sort cases into the boxes you expected.

If the user is around, ask them to read the first ten or so and say what bothers them, before you show your labels. They know what a bad answer costs, and seeing yours first will steer them.

Three habits keep the labels honest:

- Record the first failure in the chain. If the parser dropped page 2, the wrong total is a symptom.
- Doubt the expected answer too. When output and expected answer disagree, check both against the input. If the expected answer is wrong, the case is a `pass`; list it under reference errors.
- Use `unsure` when the input doesn't give the answer. List these as questions for someone who knows the work. A guess here ends up in the evals as truth.

Read every case when the set is small. For a large set, read random cases until about 15 in a row show no new kind of failure, and report how many you read.

### 3. Group the notes into failure types

Put similar notes together and name each group after what goes wrong: "invents a PO number when none is printed", not "hallucination". Someone should be able to picture the bug from the name. Aim for four to eight types at most, and leave a one-off as a one-off.

Write a one-line definition for each, including where it stops if two are close. Then go back and label every failure again with the final list, because early labels drift.

### 4. Find the cause

Give each failure one cause:

| Cause | What it looks like | Where the fix goes |
|---|---|---|
| `input` | Bad scan, cut-off text, missing page | Parsing or ingestion |
| `retrieval` | The needed passage was never fetched | Search, chunking |
| `instructions` | The prompt is silent, unclear, or asks for the wrong thing | Prompt or schema |
| `model` | Input and instructions are clear, and it still got it wrong | Examples, splitting the task, a different model |
| `after` | The model was right and later code broke it | Ordinary code |
| `tool` | Wrong tool, wrong arguments, or an error ignored | Tool definitions, error handling |

Quote the evidence: the prompt line, the missing text, the log entry. Before choosing `model`, reread the prompt as if you knew nothing about the project. If a new hire could make the same mistake from those instructions, the cause is `instructions`.

A cause is a hypothesis until a fix changes the result. Say which ones you tested.

### 5. Count

Write one JSON object per line to `labels.jsonl`:

```json
{"id": "r02", "sample": "random", "verdict": "fail", "note": "Swapped day and month; due date 15/04 shows day-first", "type": "swaps day and month", "cause": "instructions", "severity": "high"}
```

`type`, `cause` and `severity` (`high`, `medium`, `low`) are for failures only. Judge severity by what happens downstream if nobody notices. If the files don't show that, call it an estimate in the report. When one case fails in two unrelated ways, give the second its own line with an id such as `r02-b` and `"extra": true`, so the case is counted once. Add fields such as `"vendor"` or `"language"` when you want to compare groups.

Then run the script from this skill's folder, so the numbers come from the file instead of memory:

```bash
python3 <skill-folder>/scripts/tally.py labels.jsonl
python3 <skill-folder>/scripts/tally.py labels.jsonl --by vendor
```

It checks the file, keeps random and targeted cases apart, and prints a likely range beside the failure rate. Small samples have wide ranges, so report the range too.

### 6. Decide what to fix first

Rank by how often it happens in the random sample, how bad it is when it does, and how cheap the fix is. A rare failure that sends money to the wrong account beats a common one that adds a stray space. When frequency and severity point different ways, prefer the fix that others depend on, then the cheaper one. Name one first fix and say why.

Try the cheap fixes first: missing or contradictory instructions, a schema that allows "not found", a validation check in code. If plain code can catch the failure at runtime (impossible dates, sums that don't add up, an ID with no matching label beside it), recommend that check whatever else you do. Test the idea on the known failures first: "the ID appears somewhere in the source" sounds safe, but it passes a customer number returned as a PO number. Describe the check in the report, and write the code only if the user wants it.

Put the exact wording of any prompt change in the report. Propose fixes and wait for a yes before changing a production prompt or pipeline, unless the user already asked you to fix it.

### 7. Turn failures into evals

Read `references/evals.md` for the file format, how to choose a grader, and how to check an LLM judge.

Write `eval-cases.jsonl` with:

- every distinct failure, linked to the case it came from
- cases that pass today, close to the failures, so a fix that breaks them gets caught
- nothing marked `unsure`, until a person has decided

Then test the evals on the outputs you already have. Save those as `outputs.jsonl`, one `{"id": "r02", "output": {...}}` per line, and run:

```bash
python3 <skill-folder>/scripts/run_evals.py eval-cases.jsonl outputs.jsonl --labels labels.jsonl
```

Known failures must fail and known passes must pass. An eval that passes a known bad output is broken. Leave a copy of the script beside the eval file, with the command to run it, so the project doesn't depend on this skill.

### 8. After a fix, measure again

Run each eval case about three times, because the same prompt can give different answers, and one pass can be luck. Then rerun the original set, label the new outputs, and compare:

```bash
python3 <skill-folder>/scripts/tally.py labels-after.jsonl --before labels.jsonl
```

For evals, compare the two versions directly:

```bash
python3 <skill-folder>/scripts/run_evals.py eval-cases.jsonl new.jsonl --before old.jsonl
```

It lists what got better and worse, and says when the difference could be luck. The same prompt gives different answers on different days, so one or two extra passes prove little.

Report what got fixed and what newly broke. Keep some cases out of the prompt and out of your sight while fixing, because a prompt tuned on every case will look better than it is.

### 9. Keep it working once it's live

An eval set nobody runs goes stale, and live inputs drift away from the ones you tested. If the feature has real users, set up or recommend:

- The evals run on every change to the prompt, model or code around it, and a drop below the agreed line blocks the release. The person who owns the feature sets that line.
- Model versions are fixed by name where the provider allows it, so an update doesn't change results without a test.
- A named person reads a random sample of live outputs each week, about 20 to start. Label them the same way, so the failure rate can be compared over time.
- The number the business cares about is tracked beside the evals: hours spent, late payments, complaints. Better evals with no change there means you fixed the wrong thing.
- Cheap signals are watched daily, such as "not found" answers, failed checks, corrections by staff and complaints. A sudden change means read some outputs.
- Every new kind of failure becomes an eval before it's fixed.
- A bad release can be switched back in minutes, with the prompt and model kept together as one version.

## Report

Write `report.md` for a reader with two minutes. Use this structure:

```markdown
# [Feature]: why it fails and what to fix first

**Fix first:** [one change, and the failures it should remove]
**How often it fails:** [x of y random cases, with the likely range], or "unknown, because no random sample"

## Failure types
| Type | Random | Targeted | Severity | Cause | Cases |

## Evidence and fixes
[For each type: one real example with the input line and the wrong output, why it happened, the fix, tested or untested]

## Needs a person
[Unsure cases, each as a question. Reference errors, each with the correct value.]

## Keeping it working
[What runs on each change, who reads the weekly sample, how to go back. Mark what exists and what's missing.]

## Limits
[How many read, how they were picked, who labelled them, what was missing]

## For the client
[Two or three sentences with no jargon: what goes wrong, what changes, how we'll know it worked]
```

Say plainly that Claude did the labelling if no person has checked it. Ask the user to check the `unsure` cases plus about ten others, since every number rests on those labels.

## Before you finish

- Every count in the report matches the script's output
- Failure rates use random cases only
- Every failure type lists its case IDs
- Known bad outputs fail the new evals
- No real personal details in the report or the eval file
