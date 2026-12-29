# AI product engineering skills

A reusable Claude Code workflow for building AI products, from the first client call to something safe to run. It has seven skills across five areas: product discovery, AI engineering, data engineering, software engineering and development quality.

I made it because the model is rarely the only thing that breaks. The ticket was vague, the prompt had no way to say "not found", the import ran twice, or a log kept someone's bank details. Each skill looks for one of those problems and leaves behind a file or a test, so the next session doesn't start from zero.

## The workflow

| Area | Skill | What you give it | What you get |
| --- | --- | --- | --- |
| Product discovery | [`client-call-to-tickets`](skills/client-call-to-tickets/SKILL.md) | A messy call transcript | Tickets backed by real quotes, open questions, a recap to send |
| AI engineering | [`document-extraction`](skills/document-extraction/SKILL.md) | Documents and the fields you need | An extractor that quotes its source and can say "not found" |
| AI engineering | [`llm-error-analysis`](skills/llm-error-analysis/SKILL.md) | Real outputs from an AI feature | Why it fails, what to fix first, and evals |
| Data engineering | [`pipeline-review`](skills/pipeline-review/SKILL.md) | An import, sync or scheduled job | Where it can lose, repeat or corrupt data, with proof |
| Software engineering | [`pii-and-cost-check`](skills/pii-and-cost-check/SKILL.md) | A feature about to see real data | Where personal data goes, and the cost per document |
| Development quality | [`client-repo-setup`](skills/client-repo-setup/SKILL.md) | A new or inherited repo | A `CLAUDE.md` that matches the code, and permissions |

Not sure where to start? [`product-engineering-workflow`](skills/product-engineering-workflow/SKILL.md) reads the project, finds the first thing that was skipped, and names one next step.

## Install

In Claude Code:

```
/plugin marketplace add cessbub/ai-product-engineering-skills
/plugin install ai-product-engineering-skills@ai-product-engineering-skills
```

If you've downloaded the repo, use the path to its folder in the first line instead.

Then ask in your own words, such as "turn this call into tickets" or "can I rerun this import safely?" To use one skill only, copy its folder into `.claude/skills/` in your project.

The scripts need Python 3.9 or later. The extraction checker is TypeScript and needs Node 24 or later to run as is. Nothing else to install.

## Project-level CLAUDE.md files

The skills know how to do the work. They don't know your project. I use a `CLAUDE.md` file in each project to give Claude lasting context on three things:

- Business requirements: who it's for, what must never happen, what's out of scope
- Architecture: how data moves, and the choices that look odd but are deliberate
- Coding conventions: the rules a linter won't catch

`client-repo-setup` writes this file from what's in the repo, starting from [this template](skills/client-repo-setup/assets/CLAUDE.template.md). Its checker finds file paths and scripts the file mentions that no longer exist. This repo has [its own](CLAUDE.md).

## Try it on a broken project

[`examples/invoice-intake`](examples/README.md) is a small invoice importer that runs offline and passes its test. It also duplicates an invoice, loses another, and makes up PO numbers. Point the skills at it, then compare with the answer list.

## Does it help?

I tested the skills on made-up cases, and wrote down where they made little difference. Results and limits are in [docs/test-results.md](docs/test-results.md).

## How it's built

- Scripts do the counting and checking. Every quote in a ticket is looked up in the transcript, and every failure rate comes from a file.
- Claude can say "I don't know". Unclear cases go to a person as a question.
- Nothing gets sent, deployed or deleted without a yes.
- The set stays small. [docs/scope.md](docs/scope.md) says what I left out, which repos I learned from, and where to go for more.

## Checks

```bash
python3 -m unittest discover -s tests
```

```bash
node --test skills/document-extraction/assets/verify-extraction.test.ts
```

## License

[MIT](LICENSE)
