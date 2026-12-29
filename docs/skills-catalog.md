# Skills catalog

What each skill needs, what it leaves behind, and what usually comes next. "Changes your code" means it edits or adds code as part of the job.

## Product discovery

| Skill | Start with | Leaves behind | Changes your code | Often next |
|---|---|---|---|---|
| [customer-feedback-analysis](../skills/customer-feedback-analysis/SKILL.md) | Reviews, support tickets, survey answers | Problems with counts and quotes, `feedback-tags.jsonl` | No | `prd-writer` |
| [ai-opportunity-assessment](../skills/ai-opportunity-assessment/SKILL.md) | Interview notes, a process, a list of AI ideas | `assessment.md`, `opportunities.json` | No | `client-call-to-tickets` |
| [client-call-to-tickets](../skills/client-call-to-tickets/SKILL.md) | A call transcript or messy notes | `tickets.md`, `tickets.csv`, `recap.md` | No | `prd-writer` for something new |

## Product design

| Skill | Start with | Leaves behind | Changes your code | Often next |
|---|---|---|---|---|
| [prd-writer](../skills/prd-writer/SKILL.md) | An idea, notes, a call or a messy PRD | A PRD where each requirement has a check and a source | No | `user-stories` |
| [user-stories](../skills/user-stories/SKILL.md) | A PRD, or a feature someone described | `docs/product/user-stories.md` | No | `uat-scenarios` and `technical-design` |
| [uat-scenarios](../skills/uat-scenarios/SKILL.md) | Stories, and a few real people | `docs/product/uat.md`, a script for the session | No | `prd-writer`, with what you learned |
| [docs-system](../skills/docs-system/SKILL.md) | A project whose docs are missing or scattered | A map, and `docs/product/traceability.md` | No, only docs | Whichever page is missing |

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
| [technical-design](../skills/technical-design/SKILL.md) | Stories that are ready to build | A two-page design, with options and a test plan | No | A build skill |
| [incident-response](../skills/incident-response/SKILL.md) | Something live that's broken | `incident.md`, and the evidence | Only after your yes | `llm-error-analysis` or `pipeline-review` |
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

## Common routes

| Situation | Route |
|---|---|
| A new client | `ai-opportunity-assessment`, `client-call-to-tickets`, `client-repo-setup`, then a build skill |
| A new feature | `prd-writer`, `user-stories`, `technical-design`, a build skill, then `uat-scenarios` |
| Deciding what to fix | `customer-feedback-analysis`, `prd-writer`, `user-stories` |
| A feature that gives bad answers | `llm-error-analysis`, the skill that built it, then `llm-error-analysis` again to compare |
| Something broke | `incident-response`, the skill that built it, then a new test |
| Going live | `pipeline-review`, `pii-and-cost-check`, `implementation-audit`, then "are we production ready?" |
