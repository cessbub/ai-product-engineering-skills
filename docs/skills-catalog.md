# Skills catalog

What each of the 44 skills does, what it needs, what it leaves behind, and what usually comes next. "Changes your code" means it edits or adds code as part of the job. "Tested on a task" means one full run on made-up data, and [test results](test-results.md) says how it went.

The [artifact registry](../skills/product-engineering-workflow/references/artifact-registry.md) says when each one's work counts as finished.

## Product discovery

| Skill | What it does | Start with | Leaves behind | Changes your code | Often next | Tested on a task |
|---|---|---|---|---|---|---|
| [problem-framing](../skills/problem-framing/SKILL.md) | Finds the real problem behind a request, using seven thinking tools | A request, a complaint or an idea | One problem in a sentence, with proof | No | `ai-opportunity-assessment` or `prd-writer` | Not yet |
| [customer-feedback-analysis](../skills/customer-feedback-analysis/SKILL.md) | Finds the real problems in reviews, tickets and surveys, counted by person | Reviews, support tickets, survey answers | Problems with counts and quotes, `feedback-tags.jsonl` | No | `prd-writer` | Not yet |
| [market-analysis](../skills/market-analysis/SKILL.md) | Compares you with what people could use in its place | A decision, and links to the alternatives | A report with a source for every fact | No | `prd-writer` | Not yet |
| [ai-opportunity-assessment](../skills/ai-opportunity-assessment/SKILL.md) | Finds where AI would help a business, where it wouldn't, and one pilot to start with | Interview notes, a process, a list of AI ideas | `assessment.md`, `opportunities.json` | No | `client-call-to-tickets` | Yes |
| [business-case](../skills/business-case/SKILL.md) | Compares building, buying, changing the work and doing nothing | A problem, and the client's own numbers | A one-page case, `options.json` | No | `prioritize-work` | Not yet |
| [client-call-to-tickets](../skills/client-call-to-tickets/SKILL.md) | Turns a messy call into tickets, open questions and a recap | A call transcript or messy notes | `tickets.md`, `tickets.csv`, `recap.md` | No | `prd-writer` for something new | Yes |

## Product design

| Skill | What it does | Start with | Leaves behind | Changes your code | Often next | Tested on a task |
|---|---|---|---|---|---|---|
| [prioritize-work](../skills/prioritize-work/SKILL.md) | Decides what comes first and what to leave out | A list of ideas, and a goal | A ranked list with reasons, `items.json` | No | `prd-writer` | Not yet |
| [prd-writer](../skills/prd-writer/SKILL.md) | Writes a PRD where every requirement can be checked and has a source. Also challenges one before it's built. | An idea, notes, a call or a messy PRD | A PRD where each requirement has a check and a source | No | `user-stories` | Not yet |
| [user-stories](../skills/user-stories/SKILL.md) | Writes stories with acceptance criteria, including the moments people forget | A PRD, or a feature someone described | `docs/product/user-stories.md` | No | `uat-scenarios` and `technical-design` | Not yet |
| [uat-scenarios](../skills/uat-scenarios/SKILL.md) | Plans tests from the user's side, for real people in real situations | Stories, and a few real people | `docs/product/uat.md`, a script for the session | No | `prd-writer`, with what you learned | Not yet |
| [docs-system](../skills/docs-system/SKILL.md) | Connects requirements, stories and tests, and finds the gaps | A project whose docs are missing or scattered | A map, and `docs/product/traceability.md` | No, only docs | Whichever page is missing | Not yet |

## AI engineering

| Skill | What it does | Start with | Leaves behind | Changes your code | Often next | Tested on a task |
|---|---|---|---|---|---|---|
| [ai-approach](../skills/ai-approach/SKILL.md) | Chooses between code and AI, prompts and training, steps and agents, and which model | One task, and real examples | A one-page choice with numbers, `runs.jsonl` | No | `eval-driven-development` | Not yet |
| [eval-driven-development](../skills/eval-driven-development/SKILL.md) | Writes the tests first, and measures against a simple baseline | A task, and someone who knows the right answers | Test cases, a baseline, `results.jsonl` | Yes, tests | A build skill | Not yet |
| [document-extraction](../skills/document-extraction/SKILL.md) | Pulls fields out of documents, with a source for each value | Documents, and the fields you need | An extractor, `verify-extraction.ts` | Yes | `llm-error-analysis` | Yes |
| [rag-architecture](../skills/rag-architecture/SKILL.md) | Answers questions from documents, with access rules and a tested search | Documents people ask about | A tested search, `questions.jsonl` | Yes | `llm-error-analysis` | Yes |
| [ml-project](../skills/ml-project/SKILL.md) | Plans or rescues a model trained on your own data | Past examples with known results | A baseline, an honest test, what to try next | Yes | `pipeline-review` | Not yet |
| [llm-error-analysis](../skills/llm-error-analysis/SKILL.md) | Reads real AI outputs to find why they fail, and turns failures into tests | Real outputs, with their inputs | `labels.jsonl`, `eval-cases.jsonl`, `report.md` | Asks first | Whichever skill built the feature | Yes |

## Data engineering

| Skill | What it does | Start with | Leaves behind | Changes your code | Often next | Tested on a task |
|---|---|---|---|---|---|---|
| [pipeline-review](../skills/pipeline-review/SKILL.md) | Finds where an import or sync can lose, repeat or corrupt data | An import, sync or scheduled job | A report with proof for each finding | No, it tests a copy | `pii-and-cost-check` | Yes |
| [product-metrics](../skills/product-metrics/SKILL.md) | Chooses the few numbers that show a product is helping | A goal, and what you can record | Definitions, today's values, warning numbers | No | `metric-report` | Not yet |
| [metric-report](../skills/metric-report/SKILL.md) | Answers a business question with a checked number and one chart | A question, and read-only access or an export | A one-page report and the saved query | No | `pipeline-review` if the data looks wrong | Not yet |
| [data-question-assistant](../skills/data-question-assistant/SKILL.md) | Lets people ask a database questions and get the right number | A database, and the questions people ask | Agreed definitions, `questions.jsonl` | Yes | `pii-and-cost-check` | Yes |

## Software engineering

| Skill | What it does | Start with | Leaves behind | Changes your code | Often next | Tested on a task |
|---|---|---|---|---|---|---|
| [technical-design](../skills/technical-design/SKILL.md) | Decides how to build something, before the code decides for you. Also data models, APIs, system design talks, C4 diagrams and decision records. | Stories that are ready to build | A two-page design, with options and a test plan | No | A build skill | Not yet |
| [ship-a-feature](../skills/ship-a-feature/SKILL.md) | Takes one feature through nine steps, from requirement to live | A story or ticket | A live feature, with tests | Yes | `production-watch` | Not yet |
| [testing-strategy](../skills/testing-strategy/SKILL.md) | Decides what to test, at which level, and with which stand-ins. Covers the testing pyramid and TDD. | Stories, or code with few tests | A test plan, and the tests that matter first | Yes, tests | `ci-pipeline` | Not yet |
| [pull-request](../skills/pull-request/SKILL.md) | Commits, writes the description, and gets it ready to merge | Finished work on a branch | A pull or merge request that can be merged | Yes, to fix checks | `ci-pipeline` | Not yet |
| [ci-pipeline](../skills/ci-pipeline/SKILL.md) | Sets up automatic checks and releases in GitHub Actions or GitLab, and measures delivery with DORA | Commands that work on your computer | A pipeline, and a way back | Yes, pipeline files | `production-watch` | Not yet |
| [security-check](../skills/security-check/SKILL.md) | Finds how an app, a change or a downloaded skill could be misused. Checks the layers and who has access. | Code you own, or a skill to install | Findings with proof and fixes | No | `pii-and-cost-check` | Not yet |
| [pii-and-cost-check](../skills/pii-and-cost-check/SKILL.md) | Maps where personal data goes, and measures cost and waiting time | A feature about to see real data | A data map, a fix list, `prices.json` | No | `product-engineering-workflow` | Yes |
| [hardware-tuning](../skills/hardware-tuning/SKILL.md) | Tunes firmware on a real device, one measured change at a time | A board, its datasheet and an instrument | A tuning log and tested settings | Yes | `ci-pipeline` | Not yet |

## Operations

| Skill | What it does | Start with | Leaves behind | Changes your code | Often next | Tested on a task |
|---|---|---|---|---|---|---|
| [production-watch](../skills/production-watch/SKILL.md) | Sets up and reads errors, speed, cost and alerts. Sets reliability targets and an error budget. | A live product, or one about to be | Alerts with an owner, a health report | Yes, for tracking | `incident-response` | Not yet |
| [incident-response](../skills/incident-response/SKILL.md) | Stops the harm, finds the cause, repairs the data and learns from it, with a root cause analysis | Something live that's broken | `incident.md`, and the evidence | Only after your yes | `llm-error-analysis` or `pipeline-review` | Not yet |
| [support-case](../skills/support-case/SKILL.md) | Works one customer problem from first message to solved | A ticket, and logs | A reply, a diagnosis, a note for engineering | No | `customer-feedback-analysis` | Not yet |
| [kubernetes-ops](../skills/kubernetes-ops/SKILL.md) | Finds out why something in a cluster isn't running | Access to the cluster | The cause with evidence, a command to approve | No, and asks before changing the cluster | `production-watch` | Not yet |
| [infrastructure-review](../skills/infrastructure-review/SKILL.md) | Checks Terraform, Helm and Docker files before they're applied | A plan, or the files | Findings, worst first | No | `ci-pipeline` | Not yet |

## Development quality

| Skill | What it does | Start with | Leaves behind | Changes your code | Often next | Tested on a task |
|---|---|---|---|---|---|---|
| [client-repo-setup](../skills/client-repo-setup/SKILL.md) | Writes a `CLAUDE.md` that matches the code, and sets safe permissions | A new or inherited repo | `CLAUDE.md`, `.claude/settings.json` | Only setup files | Any skill | Yes |
| [ai-assisted-coding](../skills/ai-assisted-coding/SKILL.md) | How to build with a coding agent and stay responsible: spec, context, plan, small batches, limits, review, done | A task, and a repo Claude can work in | A one-page spec, a checked change | Yes | `review-changes` | Not yet |
| [debugging](../skills/debugging/SKILL.md) | Finds the cause with evidence, fixes it, and adds a test so it stays fixed. Covers slow pages and queries too. | Something that fails | The cause, a small fix, a regression test | Yes | `review-changes` | Not yet |
| [clean-code](../skills/clean-code/SKILL.md) | Makes code easier to read and change, without changing what it does. Explains SOLID, KISS, DRY and YAGNI. | Code that works and is hard to follow | The same behaviour in clearer code | Yes, or a review only | `review-changes` | Not yet |
| [review-changes](../skills/review-changes/SKILL.md) | Reads a change before it's merged and says what would break | A branch, a pull request or a diff | A verdict and ranked findings | No | `pull-request` | Not yet |
| [implementation-audit](../skills/implementation-audit/SKILL.md) | Compares what was built with what was asked for | A spec and the code | `audit.json`, `audit.md` | No | Fix the gaps, then audit again | Yes |
| [teach-me-the-code](../skills/teach-me-the-code/SKILL.md) | Walks you through code and quizzes you on it | Code you own and can't explain | `learning-notes.md` | No, it tests a copy | Another session | Yes |

## Client work

| Skill | What it does | Start with | Leaves behind | Changes your code | Often next | Tested on a task |
|---|---|---|---|---|---|---|
| [client-engagement](../skills/client-engagement/SKILL.md) | Runs a client project: roles, decisions, risks, and learning from it | A new or messy client project | `docs/raid.md`, roles, decisions with a name and a date | No, only docs | `client-communication` | Not yet |
| [client-communication](../skills/client-communication/SKILL.md) | Finds the right words and order for clients, executives and engineers, bad news included | Something to say, and who it's for | A draft for you to send | No | `client-engagement` | Not yet |

## All of them

| Skill | What it does | Start with | Leaves behind | Changes your code | Often next | Tested on a task |
|---|---|---|---|---|---|---|
| [product-engineering-workflow](../skills/product-engineering-workflow/SKILL.md) | Picks the next step, saves progress, runs the go-live check, and holds the personas, the handoff protocol and the artifact registry | "What's next?", "continue", "are we ready?" | `progress.md`, `production-review.md` | Only when you say continue | The skill it names | Yes |

The [independent-reviewer](../agents/independent-reviewer.md) agent answers "are we ready?" and "did we build it?" for work done in the same conversation. It uses the workflow and audit skills, and changes nothing.

## Common routes

| Situation | Route |
|---|---|
| A new client | `client-engagement`, `ai-opportunity-assessment`, `client-call-to-tickets`, `client-repo-setup`, then a build skill |
| A weekly client update | `product-engineering-workflow`, `client-engagement`, `client-communication` |
| A new feature | `prd-writer`, `user-stories`, `ship-a-feature`, then `uat-scenarios` |
| Working with a coding agent | `client-repo-setup`, `ai-assisted-coding`, `review-changes` |
| A bug | `debugging`, `review-changes`, `pull-request` |
| One change | `clean-code`, `review-changes`, `pull-request` |
| Someone asks for a chatbot | `problem-framing`, `ai-opportunity-assessment`, `business-case` |
| Too many ideas | `prioritize-work`, `prd-writer` |
| Deciding what to fix | `customer-feedback-analysis`, `prd-writer`, `user-stories` |
| A new AI feature | `ai-approach`, `eval-driven-development`, a build skill, then `llm-error-analysis` |
| A feature that gives bad answers | `llm-error-analysis`, the skill that built it, then `llm-error-analysis` again to compare |
| Something broke | `incident-response`, `kubernetes-ops` if it runs in a cluster, the fix, then `production-watch` for a better alert |
| A customer has a problem | `support-case`, then `incident-response` if others have it too |
| Someone wants a number | `metric-report`, then `data-question-assistant` if they keep asking |
| Entering a market | `market-analysis`, `customer-feedback-analysis`, `prd-writer` |
| Going live | `pipeline-review`, `security-check`, `pii-and-cost-check`, `implementation-audit`, then "are we production ready?" |
