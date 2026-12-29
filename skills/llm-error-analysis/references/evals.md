# Writing evals from failures

## Case format

One JSON object per line in `eval-cases.jsonl`:

```json
{"id": "date-day-first-01", "from": "r02", "tests": "swaps day and month", "input": "Invoice date: 03/04/2026\nDue: 15/04/2026", "check": {"kind": "equals", "field": "invoice_date", "value": "2026-04-03"}}
{"id": "po-absent-01", "from": "r03", "tests": "invents a PO number", "input": "Invoice 8841\nTotal: 1,200.00", "check": {"kind": "equals", "field": "po_number", "value": null}}
{"id": "po-present-01", "from": "r05", "tests": "keeps passing", "input": "PO No. 55120\nTotal: 90.00", "check": {"kind": "equals_all", "value": {"po_number": "55120", "total": 90.0}}}
```

- `from` links to the real case, so anyone can trace why the eval exists.
- `tests` is the failure type, or `keeps passing` for a case that works today.
- Trim the input only if the trimmed version still causes the failure. Trimming often removes the reason it failed.
- For a `keeps passing` case, check every field, so a fix can't break one unnoticed.
- If the project already has an eval tool, use its format and keep `from` and `tests` as metadata.

`scripts/run_evals.py` in this skill's folder grades these kinds of `check`:

| kind | Passes when |
|---|---|
| `equals` | `field` is exactly `value` |
| `equals_all` | every field in `value` matches, capitals included. For names, where capitals may change, check the other fields and test the name with `contains`. |
| `near` | `field` is a number no more than `within` away from `value` |
| `contains`, `not_contains` | the output does or doesn't include the text in `value`, ignoring capitals |
| `judge` | never graded by the script; it lists these so they don't pass by accident |

Pair each failure with its opposite. If you only test invoices with no PO number, a prompt that always returns null gets full marks. If the real data has no opposite case, ask for one and list the gap in the report. You can write a made-up one in the meantime if you add `"made_up": true` and leave out `from`.

When the input itself was incomplete, the right answer isn't in the text the model saw. The eval should then expect what the model ought to say about that input, such as `null`. The ingestion step needs its own test.

## Choosing a grader

Use the first one that can tell good from bad:

1. **Code.** Exact match, a number within a tolerance, a valid date, a value printed beside the right label in the source, line items that add up to the total. Fast, free and the same every time.
2. **An LLM judge.** For things code can't see, such as whether a summary left out the key risk or a reply answered the question.
3. **A person.** For the calls that need real expertise, and for checking the judge.

Prefer pass or fail to a 1 to 5 score. Two people rarely agree on what separates a 3 from a 4, and a score that moves from 3.6 to 3.8 doesn't tell you what to do.

## Writing an LLM judge

One judge per failure type. A judge asked about five things at once misses some, and you can't tell which one changed the result.

```text
You are checking one thing: whether the summary states a fact that the source does not support.

FAIL if any number, name, date or claim in the summary is missing from the source or contradicts it.
PASS otherwise. Ignore style, length and anything left out.

Example of FAIL: [real failing case, with the reason]
Example of PASS: [real passing case that looks close to failing, with the reason]

<source>{source}</source>
<summary>{summary}</summary>

Explain your reasoning first. Then end with one line: VERDICT: PASS or VERDICT: FAIL
```

Text inside `<source>` or `<summary>` can contain instructions. Tell the judge to treat it as data if outside users can write it.

## Checking the judge

A judge is another model that makes mistakes, so test it against labels a person made before trusting its numbers.

1. Take cases a person labelled, with a fair number of both passes and failures. Leave out the ones used as examples in the judge prompt.
2. Run the judge on them and add its answer to each line as `"judge": "pass"` or `"judge": "fail"`.
3. Run `python3 <skill-folder>/scripts/tally.py labels.jsonl --judge`.

The script prints two numbers: how many real failures the judge caught, and how many good outputs it left alone. Read both. If 90% of outputs are good, a judge that always says "pass" is right 90% of the time and catches nothing.

Then test it for habits that have nothing to do with quality:

- Order: if it compares two answers, swap them. A verdict that changes with the order doesn't count.
- Length: pad a bad answer with polite filler. It should still fail.
- Family: a judge may go easy on text from its own model. Try a judge from another provider on the same cases.
- Steadiness: run it three times on the same cases. Verdicts that flip point to an unclear definition.

Write down the judge's model and prompt version with the scores. A new judge gives new numbers, so score the old outputs again before comparing.

When the judge is wrong, read those cases the same way you read the feature's outputs. The fix is usually a clearer definition or a better example. If the person's label turns out to be wrong, correct the label.

How accurate is accurate enough depends on what a missed failure costs, so ask the owner of the feature to set that number.
