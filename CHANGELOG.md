# Changelog

## 0.19.0, December 30, 2026

- `product-engineering-workflow` designs new products and features with Google's Elephant-Goldfish Model before building: one session writes the design, and new agents that haven't seen the conversation review it. It says what to do when that plugin isn't installed.

## 0.18.2, December 29, 2026

- The README shows how the skills follow the tasks in a real job post for an engineer who builds AI products.
- A link to the word list, which was removed, is gone.

## 0.18.1, December 29, 2026

- The README is rewritten in simpler words, talks to you, and explains the terms it uses.
- It says earlier and more plainly what the skills add to plain Claude, and when plain Claude is enough.
- A "Start here" list gives a command for each common situation. Each role's skills and steps are on the personas page.

## 0.18.0, December 29, 2026

Eleven skills got the examples, rules and formats that fresh readers had to guess at.

- `product-metrics` turns a metric into recorded events, and says how to judge a launch. `ml-project` starts by saying exactly what's predicted, and has a cut-off step and a report. `market-analysis` has an evidence log, a fair way to compare prices, and a rule for the decision.
- `client-engagement` covers taking over midway, change requests and closing, with templates. The OODA part is shorter.
- `kubernetes-ops` says how to go back safely for each kind of setup. `infrastructure-review` previews CloudFormation, Helm and Docker too, and traces a bill that went up.
- `document-extraction` covers scans and line items. `rag-architecture` has pass marks and sizes to start from. `pipeline-review` traces missing records, and says what to check before a rerun. `ci-pipeline` has a full GitHub release, a way back and an eval gate.
- The invoice checker checks each line and what the lines add up to. Before this, a list of lines passed without being checked.
- `classify_report.py` accepts several runs and cases added on purpose, lists what got worse, and shows the top few. `score_fields.py` scores the rows of a table, reads decimal commas and notices invented fields. `delivery_metrics.py` counts a whole period, quiet days included.
- A second fresh reader found 25 mistakes in this round, which are fixed.

## 0.17.4, December 29, 2026

- The README has a section on contributing.

## 0.17.3, December 29, 2026

- Shorter README, catalog and test results.

## 0.17.2, December 29, 2026

- The independent reviewer has its own bar in the diagram again, between Test and Deploy.

## 0.17.1, December 29, 2026

- The agent diagram and the table under it now follow six stages: plan, design, build, test, deploy and maintain.

## 0.17.0, December 29, 2026

The rest of the independent review.

Safety:
- Removing a worktree shows ignored files first, so an `.env` file or local database isn't lost.
- Reports never replace a file that somebody wrote by hand.
- `ship-a-feature` asks for a security check, a privacy check, evals and the go-live checklist when a feature needs them. The checklist has a line for a finished security check.
- `incident-response` cuts off access after a leak, `support-case` confirms who owns an account, and `production-watch` asks before going back a version.
- Secret scanners hide the values, and the settings template covers `.env` files in every folder.

Checks that passed too easily:
- Ticket quotes can't hide a nearby "not" or name the wrong speaker, and doubtful ones are pointed out. Audits need a real test file and more than a bracket as evidence.
- The docs, RAID and handoff checkers report what they can't read, and refuse AI names with a version, and roles in place of a person.
- Release gates need 30 cases behind the number they check. The database checker compares large whole numbers exactly. `--access` checks every passage a search returned.
- The invoice checker also catches rows with the currency after each amount.
- The skill scanner points out git hooks that run by themselves.
- The personal data scan knows North American phones and Amex, and the change checker sees conditional skips and changed test answers.

Also:
- Corrected advice on flaky tests, alerts for fast failures, silent nightly jobs, index builds, labels and rank fusion.
- A second reviewer checked these fixes and found 12 more problems in them, which are fixed too.
- Every script is tested with damaged files, and CI runs Python 3.9 too.
- The README puts installation first.

## 0.16.0, December 29, 2026

Seven fixes after an independent review.

- Skill descriptions are about a quarter of their old length, and the right skill loads more often in real sessions: 71 of 96 requests, up from 51. The longer guidance moved into each skill. `tests/loading/run.py` repeats the test.
- The `independent-reviewer` finds out what a copied project can still reach, and replaces it, before running anything.
- The cost comparison names a winner only if it beats every other option.
- The database answer checker no longer accepts a rate that's slightly off. A question can allow rounding with `within`.
- The invoice checker sends a line with several amounts to a person.
- The skill scanner finds text hidden in variation selectors and more risky commands, and never calls a skill clean when it skipped a folder of packages.
- The GitLab example deploys only after the tests pass.

## 0.15.0, December 29, 2026

- A handoff protocol: what each role hands over, when it's ready, and when to send it back.
- An artifact registry: what each skill leaves behind, and when that counts as finished. A script finds work made from an older version of its source, agreements with nobody's name on them, and incomplete handoffs.
- `prd-writer` can challenge a PRD before anyone builds it, and the `independent-reviewer` can give that verdict too.
- New pages: designing data and APIs in `technical-design`, slow code and N+1 queries in `debugging`, and sharing one set of rules between AI tools in `client-repo-setup`.
- `ai-assisted-coding` asks an agent how it knows something, in place of a percentage.

## 0.14.0, December 29, 2026

- Two new skills for working with clients: `client-communication` covers BLUF, the Pyramid Principle, SCQA, MECE, STAR and hard messages. `client-engagement` covers RACI, DACI, a RAID log, pre-mortems, the OODA loop and post-mortems.
- A script that checks a RAID log or RACI table for missing owners, passed dates and work with two people in charge.
- The project lead now looks after the client side too.

## 0.13.0, December 29, 2026

- Two new skills: `ai-assisted-coding`, for working with a coding agent and staying responsible for the result, and `debugging`. With the skills already here, they cover 13 methods, from spec-driven development to rubber duck debugging.
- A script that measures a change and points at things agents do quietly, such as switching off a test or ignoring an error.
- `teach-me-the-code` can be a rubber duck, and the `CLAUDE.md` template has a better start for "Done means".

## 0.12.0, December 29, 2026

- Eighteen software engineering frameworks, from SOLID to SLOs, added to skills that were already here. No new skills, so nothing extra to choose from.
- `technical-design` has pages on talking through a system design, C4 diagrams and the twelve factors, and a template for decision records.
- `clean-code` explains SOLID, KISS, DRY, YAGNI and separation of concerns, and says when to ignore each one.
- `production-watch` sets reliability targets, with a script for the error budget. `ci-pipeline` measures delivery with the five DORA measures, also with a script.
- `security-check` looks at layers and least privilege, `testing-strategy` covers the testing pyramid and TDD, and `incident-response` has a page on root cause analysis.

## 0.11.0, December 29, 2026

- Three new skills for AI engineering: `ai-approach`, `eval-driven-development` and `ml-project`. With the skills already here, they cover 16 frameworks, from agent vs. workflow to CRISP-DM.
- Two new scripts: one compares setups by quality, cost and speed, and works out what a cascade would score. The other makes a confusion matrix with precision, recall and F1, next to a baseline.
- `rag-architecture` explains the RAG triad, and `llm-error-analysis` says how to test a judge for habits such as preferring long answers.
- Two skills pointed to skills that aren't in this repo. They now point to ones that are.

## 0.10.0, December 29, 2026

- Four new skills for product and business judgment: `problem-framing`, `prioritize-work`, `business-case` and `product-metrics`. Together they cover 15 frameworks, from 5 Whys to HEART, and pick the one that fits your question.
- Two new scripts: one scores a backlog as ranges and says which items are too close to call, and one compares costs, benefits and payback time.
- [Scope](docs/scope.md) credits the people behind each framework.

## 0.9.0, December 29, 2026

- The README opens with a diagram of how each agent helps build an AI product, and which part of the job it covers. The everyday phrases moved to [their own page](docs/what-to-say.md).
- New skill: `clean-code`, for making code easier to read without changing what it does.
- Every persona says which part of an AI product engineer's job it covers.

## 0.8.0, December 29, 2026

- Six new personas: software engineer, reliability engineer, data analyst, support engineer, product researcher and hardware engineer.
- Thirteen new skills: `ship-a-feature`, `testing-strategy`, `review-changes`, `pull-request`, `ci-pipeline`, `production-watch`, `kubernetes-ops`, `infrastructure-review`, `security-check`, `metric-report`, `support-case`, `market-analysis` and `hardware-tuning`.
- A script that points at hidden characters and risky commands in a skill before you install it.
- The privacy checker now covers security too, and incidents moved from the tech lead to the reliability engineer.
- The README groups everyday situations by what you're doing.

## 0.7.0, December 29, 2026

- New product designer persona, with four new skills: `prd-writer`, `user-stories`, `uat-scenarios` and `docs-system`. A script links requirements to stories to tests, and finds the gaps.
- New skills: `customer-feedback-analysis`, `technical-design` and `incident-response`.
- Every persona now says what it needs, what it leaves behind and what good looks like.

## 0.6.0, December 29, 2026

- Agent personas: say "act as my data engineer" and Claude works in that role, with its own skills, first question and limits.
- Added a picture of the harness architecture, in light and dark.

## 0.5.0, December 29, 2026

- New agent: `independent-reviewer`, which checks finished work without having seen it being built.
- Added pages on how it works and what each skill needs, leaves behind and leads to.
- `client-repo-setup` checks whether Claude can test its work and reach what it needs.
- The README follows a clearer order: the problem, everyday use, how it works, roles, principles, catalog and installation.

## 0.4.0, December 29, 2026

- `product-engineering-workflow` picks up where you left off and wraps up for the day, using a `progress.md` file that a script checks.
- The session that wrote the code can't declare it ready to go live.
- The README starts with everyday situations and what to say.

## 0.3.0, December 29, 2026

- New skill: `data-question-assistant`, with a script that tests generated SQL by its results.
- Added field-by-field scoring for extraction, a check for lucky eval gains, waiting times, and a cleaner for hidden characters.
- Added field notes from 14 engineering articles.

## 0.2.0, December 29, 2026

- New skills: `ai-opportunity-assessment`, `rag-architecture`, `implementation-audit` and `teach-me-the-code`.
- Added the production checklist, a second practice project, and tests that feed damaged files to every script.
- Rewrote the extraction checker, which could accept an invoice number as a PO number.

## 0.1.0, December 29, 2026

- First seven skills, with scripts, tests and a practice project.
