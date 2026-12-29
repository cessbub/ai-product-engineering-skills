# Scoring labels

## Format for classify_report.py

One JSON object per line:

```json
{"id": "t1", "truth": "urgent", "predicted": "urgent", "score": 0.91}
{"id": "t2", "truth": "normal", "predicted": "urgent", "score": 0.62}
{"id": "t3", "truth": "urgent", "predicted": "normal", "score": 0.35}
{"id": "t4", "truth": "normal", "predicted": null, "score": 0.12}
```

| Field | Notes |
|---|---|
| `truth` | The label a person agreed on |
| `predicted` | What the feature said. Use `null` when it gave no answer or a label that doesn't exist. |
| `added` | Optional. `true` for a case you added on purpose, such as an extra rare one. It counts for recall, and is left out of precision and accuracy, because those depend on the natural mix. |
| `score` | Optional, from 0 to 1. How strongly it believes in the label you pass to `--positive`, and not in whichever label it chose. |

A baseline file has the same format and the same ids.

To record several runs, repeat the id with a new `predicted`. The script then uses the least good answer: if any run got it wrong, the case is wrong. It lists the cases that changed between runs, because an answer that depends on the day needs work even when it's usually right.

## An example by hand

100 messages, 10 of them urgent. The model marks 8 as urgent, and 6 of those are.

| | It said urgent | It said normal |
|---|---|---|
| **Really urgent** | 6 | 4 missed |
| **Really normal** | 2 false alarms | 88 |

- Precision: 6 of 8, so 75%. When it says urgent, believe it three times out of four.
- Recall: 6 of 10, so 60%. Four urgent messages were ignored.
- F1: 67%, from 2 x 0.75 x 0.60 / (0.75 + 0.60).
- Accuracy: 94 of 100. It sounds good until you see that always saying "normal" gets 90.

If an ignored urgent message costs far more than a false alarm, move the cut-off down. You might get 9 of 10 urgent ones with 15 false alarms. Precision falls to 38%, and that can still be the right choice.

## More than two labels

Every label gets its own precision and recall. The average over labels treats a rare label as seriously as a common one, so look at it beside the single worst label.

If a case can have several labels at once, score each label as its own yes or no question.

## How many cases

The rare label decides. For a rough idea of recall, you want at least 30 cases of it, and more if you'll promise a number to a client. Collect extra ones on purpose, and mark them as added. Precision and accuracy depend on how common a label is, so work those out only on cases in their natural mix.
