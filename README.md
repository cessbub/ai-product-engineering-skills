# AI product engineering skills

A reusable Claude Code workflow for building AI products, from the first client call to something safe to run. It has twelve skills across five areas: product discovery, AI engineering, data engineering, software engineering and development quality.

I made it because the model is rarely the only thing that breaks. The ticket was vague, the prompt had no way to say "not found", the import ran twice, or a log kept someone's bank details. Each skill looks for one of those problems and leaves behind a file or a test, so the next session doesn't start from zero.

## The workflow

| Area | Skill | What you give it | What you get |
| --- | --- | --- | --- |
| Product discovery | [`ai-opportunity-assessment`](skills/ai-opportunity-assessment/SKILL.md) | Interview notes, or a list of AI ideas | Where AI helps, where it doesn't, and one pilot to start with |
| Product discovery | [`client-call-to-tickets`](skills/client-call-to-tickets/SKILL.md) | A messy call transcript | Tickets backed by real quotes, open questions, a recap to send |
| AI engineering | [`document-extraction`](skills/document-extraction/SKILL.md) | Documents and the fields you need | An extractor that quotes its source and can say "not found" |
| AI engineering | [`rag-architecture`](skills/rag-architecture/SKILL.md) | Documents people ask questions about | A tested search, access rules, and answers with sources |
| AI engineering | [`llm-error-analysis`](skills/llm-error-analysis/SKILL.md) | Real outputs from an AI feature | Why it fails, what to fix first, and evals |
| Data engineering | [`pipeline-review`](skills/pipeline-review/SKILL.md) | An import, sync or scheduled job | Where it can lose, repeat or corrupt data, with proof |
| Data engineering | [`data-question-assistant`](skills/data-question-assistant/SKILL.md) | A database people want to ask questions | Agreed definitions, limits the database enforces, and tested numbers |
| Software engineering | [`pii-and-cost-check`](skills/pii-and-cost-check/SKILL.md) | A feature about to see real data | Where personal data goes, and the cost and waiting time per document |
| Development quality | [`client-repo-setup`](skills/client-repo-setup/SKILL.md) | A new or inherited repo | A `CLAUDE.md` that matches the code, and permissions |
| Development quality | [`implementation-audit`](skills/implementation-audit/SKILL.md) | A spec and the code | What was built, what's missing, and proof for each |
| Development quality | [`teach-me-the-code`](skills/teach-me-the-code/SKILL.md) | Code you own but can't explain yet | A guided walk with questions, and notes on what you can explain |

Not sure where to start? [`product-engineering-workflow`](skills/product-engineering-workflow/SKILL.md) reads the project, finds the first thing that was skipped, and names one next step. Ask it "are we production ready?" and it goes through a [31-point checklist](skills/product-engineering-workflow/references/production-checklist.md), with evidence for each point.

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

## Built for production

A demo and a product that people rely on need different things. Each skill that builds or reviews something also covers what happens when it fails, who gets told, what limits the cost, and how to go back to the last version. They ask for evidence, so "we have tests" counts as unknown until someone runs them.

I also compared the skills with 14 write-ups from teams at Uber, Dropbox, LinkedIn, Grab and others who run this at a large scale. [Field notes](docs/field-notes.md) shows what they found and what I changed because of it.

## Try it on a broken project

[Two small projects](examples/README.md) run offline, pass their tests, and are broken on purpose. One imports invoices, and it duplicates one and loses another. The other answers questions about company policies, and tells anyone who asks what people earn. Point the skills at them, then compare with the answer lists.

## Does it help?

Not always. On short, tidy tests, Claude did about as well without them. What the skills add is a fixed set of steps, files you can reuse, and scripts that catch made-up quotes and wrong counts. Results and limits are in [docs/test-results.md](docs/test-results.md).

## How it's built

- Scripts do the counting and checking. Every quote in a ticket is looked up in the transcript, every line of code in an audit is looked up in the repo, and every failure rate comes from a file.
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
