# Test results

Tested on December 29, 2026, with Claude Opus 5.6 in Claude Code. All the data is made up. Each test ran once, and Claude graded the results against a checklist written beforehand, so treat these as early signs. No person has checked the grading.

## With and without the skill

Two skills got the same request twice, once with the skill and once without.

| Skill | Test | With | Without |
|---|---|---|---|
| `llm-error-analysis` | 16 invoice results with planted mistakes, a wrong answer key and an unclear date | 9 of 9 checks | 8 of 9 |
| `client-call-to-tickets` | A 15-minute call where the client changes their mind, two people disagree, and one remark is private | 13 of 13 checks | 12 of 13 |

The gap is small. Claude is already good at both jobs when the input fits on a page or two. Here is where the results differed:

- Without `llm-error-analysis`, a person's name and email ended up in the eval file.
- Without `client-call-to-tickets`, the open question about automatic declines was left off the list to ask. With the skill, each ticket also came with a quote checked against the transcript.
- The run without the skill noticed that six minutes of the call were missing. The skill's run didn't. The script now looks for gaps.

What the skills add for now is the same steps and files each time, with the counting done by a script. I haven't tested them on long or messy real data, where I'd expect a bigger difference.

## On the broken example project

Four skills ran on [`examples/invoice-intake`](../examples/README.md), with no comparison run.

| Skill | Result |
|---|---|
| `pipeline-review` and `pii-and-cost-check` | Found 11 of the 12 planted problems, and others I hadn't planted, such as a file path that can read outside its folder. Missed the supplier query on every row. |
| `document-extraction` | All six invoices had a wrong date and one had a made-up PO number. After the fix, no wrong value was saved, and four of the six went to a person. |
| `client-repo-setup` | Wrote a `CLAUDE.md` that passes the checker. Nobody has tried it in a fresh session yet. |

The model in that project is a stand-in, so these results say nothing about how accurate a real one would be.

## What the tests changed

- The extraction checker accepted `55` when the page said `5512`, and `100` for `-100.00`. Both are fixed, with tests.
- The personal data scanner skipped databases and still said "no matches". It now reads SQLite, and says when it couldn't scan anything.
- The eval format had no way to run the evals, so `llm-error-analysis` got a script for it.
- The ticket export dropped assumptions and the label for work nobody asked for. Both are in it now.

I tested the scripts again after these changes. I haven't rerun the full skill tests.

`product-engineering-workflow` hasn't been tested.
