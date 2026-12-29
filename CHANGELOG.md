# Changelog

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
