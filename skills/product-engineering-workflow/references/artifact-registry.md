# Artifact registry

What each skill leaves behind, and what "finished" means. If the last column isn't true yet, the work isn't ready to hand over.

Paths are suggestions. Keep the project's own structure if it has one, and write the real path in `docs/artifacts.md`.

## Deciding what to build

| Skill | Leaves behind | Usual place | Finished when |
|---|---|---|---|
| `problem-framing` | The problem in one sentence, with proof | `docs/product/problem.md` | It has no solution in it, and says what's still a guess |
| `customer-feedback-analysis` | Problems, counted by person | `docs/research/`, with `feedback-tags.jsonl` | Every quote is real, and the script passes |
| `market-analysis` | A comparison, a recommendation and an evidence log | `docs/research/` | Every fact has a link and a date |
| `ai-opportunity-assessment` | One pilot, and what not to build | `assessment.md`, `opportunities.json` | Every number has a source |
| `business-case` | One page with a recommendation | `docs/product/business-case.md`, `options.json` | "Do nothing" was compared too |
| `prioritize-work` | A ranked list with reasons | `docs/product/priorities.md`, `items.json` | It says what's left out |
| `client-call-to-tickets` | Tickets and a recap | `tickets.md`, `tickets.csv`, `recap.md` | Every ticket has a quote from the call |
| `prd-writer` | The PRD | `docs/product/prd.md` | Each requirement has a check and a source, and a person agreed |
| `user-stories` | Stories with criteria | `docs/product/user-stories.md` | Every must-have requirement has one |
| `uat-scenarios` | Test scenarios and results | `docs/product/uat.md` | A named person ran the must-haves |
| `docs-system` | A map, and what's connected to what | `docs/README.md`, `docs/product/traceability.md` | The script finds nothing to fix |

## Building it

| Skill | Leaves behind | Usual place | Finished when |
|---|---|---|---|
| `client-repo-setup` | Rules for the repo | `CLAUDE.md`, `.claude/settings.json` | The commands in it were run |
| `technical-design` | A two-page design, and decision records | `docs/design/`, `docs/decisions/` | It covers failure and the way back, and the owner agreed |
| `ai-assisted-coding` | A one-page spec, and a checked change | `docs/specs/` | The change does what the spec says |
| `ai-approach` | How the feature uses AI, with numbers | `docs/design/`, `runs.jsonl` | A simpler setup was tried first |
| `eval-driven-development` | Test cases, a baseline, a score | `evals/` | It beats the baseline on cases nobody tuned on |
| `document-extraction` | The extractor and its checks | Code, `truth.jsonl` | Each field is scored by itself |
| `rag-architecture` | The search, the answers and their tests | Code, `questions.jsonl` | Search and answers have separate scores |
| `ml-project` | A trained model and an honest test | Code, `docs/reports/` | It beats the baseline on unseen data |
| `data-question-assistant` | Agreed definitions, tested answers | Code, `questions.jsonl` | Owners agreed to the definitions |
| `ship-a-feature` | A live feature | Code, `progress.md` | Someone checked it from outside |
| `hardware-tuning` | A tuning log and final settings | `docs/tuning/` | It passed from cold |

## Checking and releasing it

| Skill | Leaves behind | Usual place | Finished when |
|---|---|---|---|
| `testing-strategy` | A test plan and the first tests | `docs/test-plan.md`, tests | Each big risk has a test, or a reason |
| `pull-request` | A pull request that can be merged | GitHub or GitLab | Checks pass, and someone approved |
| `ci-pipeline` | Automatic checks and a way back | The pipeline file | Going back was tried once |
| `implementation-audit` | Each requirement, with proof | `audit.md`, `audit.json` | Each line was run and not only read |
| `pipeline-review` | Findings with proof | `docs/reviews/` | Each was shown on a copy |
| `security-check` | Findings with fixes | `docs/reviews/` | Each was proven, or is marked "possible" |
| `pii-and-cost-check` | A data map, and cost per use | `docs/reviews/`, `prices.json` | Costs come from real runs |
| `infrastructure-review` | Findings, worst first | `docs/reviews/` | It names what would be destroyed |

## Running it and learning

| Skill | Leaves behind | Usual place | Finished when |
|---|---|---|---|
| `production-watch` | Alerts and reliability targets | The monitoring tool, `docs/runbook.md` | Each alert has an owner and a first step |
| `incident-response` | What happened, and what changes | `docs/incidents/` | The cause has evidence, and actions have names |
| `support-case` | A reply, and a note for the developers | The ticket | The customer says it works |
| `kubernetes-ops` | The cause, and the change that was made | The ticket, git | It's still healthy ten minutes later |
| `product-metrics` | What to measure, with today's values | `docs/product/metrics.md` | Each number has a warning number |
| `metric-report` | A number, a chart and the query | `docs/reports/` | It was compared with a trusted number |
| `llm-error-analysis` | Labels, causes and new eval cases | `error-analysis/` | Known failures fail the new evals |
| `client-engagement` | The agreement, roles, changes and risks | `docs/agreement.md`, `docs/changes/`, `docs/raid.md` | Each open line has one owner and a date |
| `product-engineering-workflow` | Where things stand, and the go-live review | `progress.md`, `production-review.md` | There's one next step, and proof for what's done |

## They change something in place

These don't leave a document of their own. Their proof goes in the pull request, or in the reply.

| Skill | Changes | Finished when |
|---|---|---|
| `clean-code` | The code, and not what it does | The same tests pass, unedited |
| `debugging` | The code, plus a test | The original steps work, and the new test failed before |
| `review-changes` | Nothing. It gives a verdict. | It says what was tried |
| `teach-me-the-code` | Nothing in the code. Notes go in `learning-notes.md`. | The person explained it back |
| `client-communication` | Nothing. It writes a draft. | The user has read it. They send it. |
