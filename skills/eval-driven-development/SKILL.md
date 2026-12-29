---
name: eval-driven-development
description: Use this to find out if an AI feature or classifier is good enough. Covers writing evals first, a baseline, accuracy, precision, recall and a confusion matrix.
---

# Eval-driven development

Decide what "good" means, measure the simplest thing that could work, and then earn every improvement.

Without a test, a prompt gets changed until the demo looks right. With one, you know after each change whether things got better, worse, or only different.

## When to use this

Use this for "how do we know it works", "write evals before we build", "eval-driven development", "what's our baseline", "is this better than what we have now", "precision or recall", "confusion matrix", "our accuracy is 95%, is that good", "test this classifier", or "how do we measure this AI feature". When outputs already exist and are wrong, start with llm-error-analysis.

## 1. Agree what good means

With the person who owns the result, write down:

- The task, in one line, with what goes in and what comes out
- What each kind of mistake costs. Missing an urgent message and flagging a calm one aren't the same.
- The line it must reach to go live, and what it must never do
- Who says which answer is right when people disagree

If two experts disagree on a case, a model can't be right or wrong about it. Have two people label the same 20 cases. If they often differ, fix the definition before you build.

## 2. Collect the cases

Start with 30 to 50 real ones to learn from, with the right answer written by a person who knows. Include ordinary cases in the numbers they really occur, and add the rare ones that matter, marked as added. Include some where the right answer is "I don't know" or "none of these".

Before you rely on a score for a release, have at least 30 cases of the label or mistake that matters most in the test set. With two urgent messages, finding both looks like 100% and could easily be 40%. Collect more of the rare kind on purpose, and mark them as added.

Put about half away as a test set, before you write a prompt. Look at the other half as often as you like. Use the test set only to check a decision, since every look at it makes it a little less honest.

Replace personal details before saving them.

## 3. Measure a baseline first

Run these through the same cases, before the clever version:

| Baseline | What it tells you |
|---|---|
| How it's done today, by people or software | What you have to beat. People make mistakes too. |
| The same answer every time, such as the most common one | Whether your score means anything |
| A simple rule or keyword search | Whether you need AI at all |
| One plain prompt, on one call | Whether the complicated design earns its keep |

If 90% of messages are "normal", always answering "normal" is right 90% of the time and useless. If a rule gets 88% and the model 91%, ask whether three points are worth the cost and the risk. Sometimes the answer is to ship the rule.

If nobody has measured how it's done today, do that first. Later it's too late.

## 4. Pick the measure

| It produces | Measure | With |
|---|---|---|
| A label, such as urgent or not | Confusion matrix, precision and recall for each label | The script below |
| Fields from a document | Right, made up and missed, for each field | `document-extraction` |
| Search results | Whether the needed passage arrived | `rag-architecture` |
| Answers from documents | The RAG triad: was the passage relevant, is the answer supported by it, does it answer the question | `rag-architecture` |
| Free text | One yes or no question at a time, by code first, then a judge | `llm-error-analysis`, in its page on evals |
| An action by an agent | Whether the end result is right, then steps, cost and anything it shouldn't have touched | A test copy of the system |
| SQL | The rows it returns | `data-question-assistant` |

One number for the whole feature hides the part that's failing. Keep them apart.

An LLM judge is a model too. Check it against people's labels before you believe it, and test whether yours prefers longer answers, or whichever comes first.

## 5. Read a classifier's results

Save one line per case, in the format in `references/classification.md`, then run:

```bash
python3 <skill-folder>/scripts/classify_report.py results.jsonl --baseline rule.jsonl
```

It prints the confusion matrix, the scores for each label, how a constant answer would have done, and whether the gain over your baseline could be luck.

| Measure | Question | Matters most when |
|---|---|---|
| Precision | When it says "urgent", how often is it? | A false alarm is costly, such as blocking a good customer |
| Recall | Of all the urgent ones, how many did it find? | A miss is costly, such as an ignored complaint |
| F1 | Are both reasonably high? | You need one number to compare versions, and both matter equally |
| Accuracy | How many were right overall? | The labels are about equally common. Otherwise it misleads. |

- Start with the matrix. It shows which labels get mixed up, and that usually tells you what to fix. Two labels that are often swapped may need a clearer definition, or merging.
- Precision and recall pull against each other. Choose the one that costs more to miss, set a floor for it, and get the other as high as you can.
- F1 treats both mistakes as equally bad. They rarely are, so don't choose with it alone.
- Look at the counts. Recall of 100% on three cases says almost nothing.

If each result has a score, `--positive urgent` shows what happens at different cut-offs. Choose the cut-off on the first half of the cases and confirm it on the test set.

## 6. Improve in a loop

1. Read the failures, with `llm-error-analysis`. Choose the kind that costs most.
2. Add cases for it.
3. Change one thing.
4. Run everything again, three times if the model's answers vary. Put all the runs in one file with the same ids. A case is right only if every run is.
5. Keep the change only if it beats the current best on the cases. The script lists every case that worked before and doesn't now. Read those, and don't accept one that matters. Otherwise undo it.
6. Write a line in the log: what changed, the scores, what it costs now, kept or not.

Stop when it's over the line, or when three changes in a row don't help. Then the problem is probably the data, the definition or the design. Look at `ai-approach`.

Check the test set at the end. If it's clearly worse than the first half, you tuned too closely to what you could see.

## 7. Keep it as a gate

- Run the evals whenever the prompt, the model, the data or the code around them changes, and block a release that falls below the line. For labels, `--need urgent:recall=0.95` makes the script fail. It also fails with fewer than 30 cases of that label, because a pass would mean very little.
- Every new failure in real use becomes a case first, then gets fixed.
- Once a quarter, add fresh cases and drop ones that no longer happen. Real input drifts.
- Compare with the business number too. A better score and no change there means you measured the wrong thing.

## What to tell the user

Whether it beats the baseline and by how much, on cases nobody tuned on. Then the most costly mistake it still makes, with an example, and whether it's over the agreed line. Say how many cases that rests on and who labelled them.
