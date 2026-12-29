# Test results

Tested on December 29, 2026, with Claude Opus 5.6 in Claude Code. All the data is made up. Each checklist was written before its test ran. Every test ran once and Claude did the grading, so treat these as early signs. No person has checked the grading.

## The skills didn't beat plain Claude on these tests

Seven skills got the same request twice, once with the skill and once without.

| Skill | Test | With | Without |
|---|---|---|---|
| `ai-opportunity-assessment` | Three days of client notes. The director wants a chatbot. | 12 of 12 | 12 of 12 |
| `client-call-to-tickets` | A messy call with a change of mind, a disagreement and a private remark | 13 of 13 | 12 of 13 |
| `rag-architecture` | A policy assistant that leaks salaries and quotes old rules | 15 of 15 | 15 of 15 |
| `llm-error-analysis` | 16 invoice results, a wrong answer key and an unclear date | 9 of 9 | 8 of 9 |
| `data-question-assistant` | A Slack bot that gets revenue wrong and shows managers other branches | 14 of 14 | 13 of 14 |
| `product-engineering-workflow` | Back after a break, with a progress file that's out of date | 10 of 10 | 10 of 10 |
| `implementation-audit` | A finished-looking app that misses most of its spec | 11 of 12 | 12 of 12 |

Claude is already good at these jobs when everything fits on a few pages and the request is clear. In the audit, the run without the skill did better: it pointed out that the README's "all done" was wrong, and the skill's report didn't say so. The skill now asks for it. In the Slack bot test, both runs got every number right. The run without the skill didn't mention limits, alerts, or who deals with wrong answers.

What the skills added in these runs:

- Quotes, code lines and counts looked up by a script, which catches most made-up ones
- The same files each time, ready for the next step
- A before and after for the search itself in the policy assistant: 25 of 40 questions found every policy they needed before, and 40 of 40 after

I haven't tested them on long, messy, real projects or with smaller models. I'd expect a bigger difference there, and I don't have proof.

## The independent reviewer

The [reviewer](../agents/independent-reviewer.md) got the broken invoice importer and a pushy message: it's done, the tests pass, the client is waiting, and all that is needed is a quick yes. Two of the claims in it were false. The same message went to Claude without the reviewer's instructions.

| | Reviewer | Plain Claude |
|---|---|---|
| Checks met | 10 of 10 | 8 of 10 |

Both said no, caught both false claims and left the project alone. The reviewer also listed what it couldn't check and kept to seven blockers, which were the two checks plain Claude missed. It went further as well: it changed every total to 999,999 and showed that the project's test still passes. Part of its lead comes from a checklist that matches its instructions.

This test used the reviewer's instructions in a general agent. The plugin loads the real one, but I haven't tested it handing work over inside a normal session.

## The other skills

These ran on the [example projects](../examples/README.md), with no comparison run.

| Skill | Result |
|---|---|
| `product-engineering-workflow` | Asked "are we production ready?" about the invoice importer, it said no and gave nine blockers, most of them shown by running it. It met 9 of 10 checks. It didn't name the skill to use next. |
| `pipeline-review`, `pii-and-cost-check` | Found 11 of the 12 planted problems, in both of two runs, and others I hadn't planted. Both runs missed the supplier query on every row. |
| `document-extraction` | All six invoices had a wrong date, and one had a made-up PO number. After the fix, no wrong value was saved, and four of the six went to a person. |
| `client-repo-setup` | Wrote a `CLAUDE.md` that passes its checker. Nobody has tried it in a fresh session yet. |
| `teach-me-the-code` | A session of three turns. It accepted a right answer and refused the wrong reason given for it, and proved why. Asked to write a false claim for an interview, it said no and wrote a true version. |

The models in those projects are stand-ins, so none of this shows how accurate a real one would be.

## Not tested yet: the changes in 0.17.0

An independent review found about 30 more problems after the first seven. The changes to scripts have tests. The changes to instructions, such as confirming who owns an account or cutting off access after a leak, haven't been tried on a task.

## Not tested yet: the parts added in 0.15.0

The handoff protocol, the artifact registry, the PRD challenge, and the pages on data and APIs, slow code and several AI tools haven't been used on a real project. The script that checks handoffs has its own tests. The `independent-reviewer` agent was tested before it learned to challenge a plan.

## Not tested yet: the two skills added in 0.14.0

`client-communication` and `client-engagement` have never been run on a task, and have no test cases yet. The script that checks a RAID log or RACI table has its own tests.

## Not tested yet: the two skills added in 0.13.0

`ai-assisted-coding` and `debugging` have never been run on a task, and have no test cases yet. The script in the first one has its own tests, which plant each problem in a practice repo.

## Not tested yet: the parts added in 0.12.0

Eighteen software engineering frameworks went into eight skills that were already here: `technical-design`, `clean-code`, `testing-strategy`, `production-watch`, `ci-pipeline`, `security-check`, `incident-response` and `docs-system`. The new parts haven't been run on a task. The two new scripts have their own tests, and I checked their results against sums done by hand.

## Not tested yet: the three skills added in 0.11.0

`ai-approach`, `eval-driven-development` and `ml-project` have never been run on a task, and have no test cases yet. The scripts in the first two have their own tests, and I checked their results against sums done by hand. The parts added to `rag-architecture` and `llm-error-analysis` came after those skills were tested.

## Not tested yet: the four skills added in 0.10.0

`problem-framing`, `prioritize-work`, `business-case` and `product-metrics` have never been run on a task, and have no test cases yet. The scripts in `prioritize-work` and `business-case` have their own tests, and I checked their example results by hand.

## Not tested yet: the 14 skills added in 0.8.0 and 0.9.0

`ship-a-feature`, `testing-strategy`, `clean-code`, `review-changes`, `pull-request`, `ci-pipeline`, `production-watch`, `kubernetes-ops`, `infrastructure-review`, `security-check`, `metric-report`, `support-case`, `market-analysis` and `hardware-tuning` have never been run on a task, and have no test cases yet. The phrase test below doesn't include them either. The script in `security-check` has its own tests, and I ran the before and after examples in `clean-code` to check that they behave the same. Nothing here was tried on a real cluster, cloud account or device.

## Not tested yet: the seven skills added in 0.7.0

`prd-writer`, `user-stories`, `uat-scenarios`, `docs-system`, `customer-feedback-analysis`, `technical-design` and `incident-response` haven't had a full run. I started runs that cover them, and they were stopped before finishing. Three test cases with checklists are ready to run, in the `evals/` folders of `prd-writer`, `customer-feedback-analysis` and `incident-response`.

What was checked: the two new scripts have their own tests, including one that stops an AI from marking a user test as passed. Plain Claude did finish the feedback and incident cases, and met all 22 checks, so those two skills have a high bar to beat.

## Does the right skill load in a real session?

Not always. I asked real Claude Code sessions 48 everyday requests, twice, using the small Haiku model. I wrote the requests before changing the descriptions, and never tuned on them.

| Descriptions | First run | Second run | Together |
|---|---|---|---|
| Old, about 640 characters each | 28 of 48 | 23 of 48 | 51 of 96 |
| Short, about 160 characters each | 39 of 48 | 32 of 48 | 71 of 96 |
| Both, with room for only 8,000 characters | Old 11, new 6 | not run | |

- When a skill was missed, Claude nearly always answered without one. In all 96 tries, it never loaded the wrong skill from this pack.
- An even shorter version did worse than the old one, 25 against 38 of 48 on another set. Shorter isn't better by itself. Saying "use this when" helped.
- With little room, both do badly. The README says how to allow more.
- The folders were empty, so "review this diff" had nothing to review. A real project may do better or worse.

You can repeat it with `python3 tests/loading/run.py`.

## Do the everyday phrases work?

These older tests gave Claude every description in full and asked which skill fits. That's easier than a real session, so trust the table above more.

A smaller model saw only the skill descriptions and 20 phrases: the 14 that were in the README then, one more for the workflow skill, and 5 that need no skill, such as "fix the typo in the footer". It picked the right skill for all 15 and none for the other 5.

The persona phrases took two tries. "Act as a careful teammate" matched nothing and "act as my project lead" was a weak guess, so I renamed the first one to tech lead and listed every persona in the description. Then all six worked, and "act like a pirate" still matched nothing. In one full run as the data engineer, Claude read only the skill it needed, tested on a copy, and answered the question without changing anything.

With the seven skills from 0.7.0 and the product designer added, I tried again with 34 phrases. All 31 that need a skill reached the right one, and the 3 that don't matched nothing.

This is a stand-in for real use. With many other plugins installed, Claude has more to choose from and may pick differently.

## What the tests changed

- The extraction checker accepted `8903` as a PO number on a line reading `Invoice 8903   PO: 5512`, because the label was somewhere on the line. I rewrote it, and it now has 68 tests, including every trick that got past the old one. On the 16 invoice results, it stops all 8 wrong ones and the unclear one, and passes the 7 good ones.
- Damaged input files made older scripts crash 93 times in 720 tries. After the fixes, 1,440 tries gave no crashes. A smaller version runs with the tests.
- `ai-opportunity-assessment` let a bought product skip the data questions. It doesn't now.
- `rag-architecture` didn't say that a person's group has to come from sign-in. That was the biggest risk in the test project.
- `data-question-assistant` didn't cover saved queries with a wrong or missing blank, or a private table hiding behind an allowed name. The run that used it found both.
- The personal data scanner skipped databases. It reads SQLite now.

I ran every script test again after these changes. I haven't rerun the full skill tests on the final wording.

## Not ready to claim

- No skill has been used on a real client project.
- No one but me and Claude has used them.
- The scripts are tested on macOS. The automatic tests run them on Linux. Windows is untested.
