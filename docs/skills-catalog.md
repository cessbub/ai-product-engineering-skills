# Skills catalog

What each skill needs, what it leaves behind, and what usually comes next. "Changes your code" means it edits or adds code as part of the job.

## Product discovery

| Skill | Start with | Leaves behind | Changes your code | Often next |
|---|---|---|---|---|
| [ai-opportunity-assessment](../skills/ai-opportunity-assessment/SKILL.md) | Interview notes, a process, a list of AI ideas | `assessment.md`, `opportunities.json` | No | `client-call-to-tickets` |
| [client-call-to-tickets](../skills/client-call-to-tickets/SKILL.md) | A call transcript or messy notes | `tickets.md`, `tickets.csv`, `recap.md` | No | One of the build skills below |

## AI engineering

| Skill | Start with | Leaves behind | Changes your code | Often next |
|---|---|---|---|---|
| [document-extraction](../skills/document-extraction/SKILL.md) | Documents, and the fields you need | An extractor, `verify-extraction.ts` | Yes | `llm-error-analysis` |
| [rag-architecture](../skills/rag-architecture/SKILL.md) | Documents people ask about | A tested search, `questions.jsonl` | Yes | `llm-error-analysis` |
| [llm-error-analysis](../skills/llm-error-analysis/SKILL.md) | Real outputs, with their inputs | `labels.jsonl`, `eval-cases.jsonl`, `report.md` | Asks first | Whichever skill built the feature |

## Data engineering

| Skill | Start with | Leaves behind | Changes your code | Often next |
|---|---|---|---|---|
| [pipeline-review](../skills/pipeline-review/SKILL.md) | An import, sync or scheduled job | A report with proof for each finding | No, it tests a copy | `pii-and-cost-check` |
| [data-question-assistant](../skills/data-question-assistant/SKILL.md) | A database, and the questions people ask | Agreed definitions, `questions.jsonl` | Yes | `pii-and-cost-check` |

## Software engineering

| Skill | Start with | Leaves behind | Changes your code | Often next |
|---|---|---|---|---|
| [pii-and-cost-check](../skills/pii-and-cost-check/SKILL.md) | A feature about to see real data | A data map, a fix list, `prices.json` | No | `product-engineering-workflow` |

## Development quality

| Skill | Start with | Leaves behind | Changes your code | Often next |
|---|---|---|---|---|
| [client-repo-setup](../skills/client-repo-setup/SKILL.md) | A new or inherited repo | `CLAUDE.md`, `.claude/settings.json` | Only setup files | Any skill |
| [implementation-audit](../skills/implementation-audit/SKILL.md) | A spec and the code | `audit.json`, `audit.md` | No | Fix the gaps, then audit again |
| [teach-me-the-code](../skills/teach-me-the-code/SKILL.md) | Code you own and can't explain | `learning-notes.md` | No, it tests a copy | Another session |

## All of them

| Skill | Start with | Leaves behind | Changes your code | Often next |
|---|---|---|---|---|
| [product-engineering-workflow](../skills/product-engineering-workflow/SKILL.md) | "What's next?", "continue", "are we ready?" | `progress.md`, `production-review.md` | Only when you say continue | The skill it names |

The [independent-reviewer](../agents/independent-reviewer.md) agent answers "are we ready?" and "did we build it?" for work done in the same conversation. It uses the workflow and audit skills, and changes nothing.

## Three common routes

| Situation | Route |
|---|---|
| A new client | `ai-opportunity-assessment`, `client-call-to-tickets`, `client-repo-setup`, then a build skill |
| A feature that gives bad answers | `llm-error-analysis`, the skill that built it, then `llm-error-analysis` again to compare |
| Going live | `pipeline-review`, `pii-and-cost-check`, `implementation-audit`, then "are we production ready?" |
