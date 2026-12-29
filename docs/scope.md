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
| A full security review | `pii-and-cost-check` covers personal data and cost only | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) has a security skill |

## What I learned from other repos

I read these in December 2026 and wrote everything here from scratch.

- [phuryn/product-engineering](https://github.com/phuryn/product-engineering) has one entry point that says where the work stands and what comes next. That shaped `product-engineering-workflow`. It also has a public list of rejected ideas, which is where this page comes from. Its rule that a fresh session reviews the code is now one of the gates.
- [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills), and [Hamel Husain's earlier version](https://github.com/hamelsmu/evals-skills), have a person read the outputs first and write what they saw before guessing why. I added both to `llm-error-analysis`.
- My own [grounded-assistant](https://github.com/cessbub/grounded-assistant) is where most of `rag-architecture` comes from: test questions before tuning, a separate test half, and checking the search before the answers.
- [tw93/Waza](https://github.com/tw93/Waza) stays at eight skills on purpose, and asks for a real failure before changing one.
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) keeps test cases for its skills in the repo.
- [vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills) includes examples you can run, which is why there's a broken project to try.
