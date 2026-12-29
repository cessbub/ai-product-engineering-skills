# Scope

## What belongs here

A skill has to fix something that went wrong in a real or test session, or that teams running these systems describe in [field notes](field-notes.md). It also has to leave a file or a check behind. Good advice alone doesn't qualify, since Claude already knows most of it.

## What I left out

| Left out | Why | Where to look |
|---|---|---|
| Judge prompts, annotation apps, scoring RAG answers | The people who teach this do it better | [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) |
| Test-first coding, debugging, planning | Covered well already | [obra/superpowers](https://github.com/obra/superpowers) |
| Spark, Kafka, dbt and warehouse guides | Each tool needs its own pack | [vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills) |
| Billing, sign-in, email and launch | Belongs with a specific stack | [phuryn/product-engineering](https://github.com/phuryn/product-engineering) |
| Kubernetes, Grafana, GitLab, Terraform and paid review scrapers | Needs a company's own systems | [addxai/enterprise-harness-engineering](https://github.com/addxai/enterprise-harness-engineering) |
| A fixed set of stages for every feature | Too heavy for everyday changes | [hujianbest/harness-flow](https://github.com/hujianbest/harness-flow), or [mattpocock/skills](https://github.com/mattpocock/skills), which it's based on |
| A full security review | `pii-and-cost-check` covers personal data and cost only | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) has a security skill |

## What I learned from other repos

I read these in December 2026 and wrote everything here from scratch.

- [phuryn/product-engineering](https://github.com/phuryn/product-engineering) has one entry point that says where the work stands and what comes next. That shaped `product-engineering-workflow`. It also has a public list of rejected ideas, which is where this page comes from. Its rule that a fresh session reviews the code is now one of the gates.
- [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills), and [Hamel Husain's earlier version](https://github.com/hamelsmu/evals-skills), have a person read the outputs first and write what they saw before guessing why. I added both to `llm-error-analysis`.
- My own [grounded-assistant](https://github.com/cessbub/grounded-assistant) is where most of `rag-architecture` comes from: test questions before tuning, a separate test half, and checking the search before the answers.
- [addxai/enterprise-harness-engineering](https://github.com/addxai/enterprise-harness-engineering) explains its layers, treats roles as one agent with different skills, and has a clear catalog. That shaped [how it works](how-it-works.md) and the [catalog](skills-catalog.md). I went the other way for one role, and made the reviewer a separate agent. Seven more skills started from topics in its catalog, and were written from scratch: `prd-writer`, `user-stories`, `uat-scenarios`, `docs-system`, `customer-feedback-analysis`, `technical-design` and `incident-response`. The idea of marking what a person decided comes from its document writing skill.
- [hujianbest/harness-flow](https://github.com/hujianbest/harness-flow) saves progress to a file so a new session can continue, lists what the agent assumed, and doesn't let the session that wrote something approve it. All three are now in `product-engineering-workflow`. Its README also shows what to say for each situation, and ours does now.
- [tw93/Waza](https://github.com/tw93/Waza) stays at eight skills on purpose, and asks for a real failure before changing one.
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) keeps test cases for its skills in the repo.
- [vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills) includes examples you can run, which is why there's a broken project to try.
