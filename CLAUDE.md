# AI product engineering skills

A Claude Code plugin with 44 skills for building AI products. People read the skills on GitHub as well as running them, so the writing matters as much as the scripts.

## Business requirements

- Goal: help one person take an AI product from a client conversation to production without skipping the parts that hurt later.
- Must never happen: a skill that invents evidence, exposes personal data, or sends, deploys or deletes something without a yes.
- Out of scope: see `docs/scope.md`. Read it before adding a skill.
- Real data: none in this repo. Companies, people and documents in `evals/` and `examples/` are made up. Never add client material.

## Architecture

Each folder in `skills/` works by itself, because people copy single folders into their projects.

| Part | Job | Where |
|---|---|---|
| Skill | Instructions Claude follows | `skills/` |
| Agent | The independent reviewer, which can't use the editing tools | `agents/` |
| Script | Counting and checking that shouldn't be left to the model | `scripts/` inside a skill |
| Reference | Detail read only when needed | `references/` inside a skill |
| Example projects | Broken on purpose, for trying the skills | `examples/` |

Deliberate choices that can look like mistakes:

- The bugs in `examples/` are planted. Don't fix them. The answer lists are in `examples/README.md`.
- `verify-extraction.ts` refuses layouts it isn't sure about. A false alarm costs a minute, and a wrong value that passes costs much more. Don't loosen it to make a case pass without adding cases that must still fail.
- Scripts use the standard library only and run on Python 3.9, so a skill works on a new Mac with nothing installed.

## Commands

```bash
python3 -m unittest discover -s tests
node --test skills/document-extraction/assets/verify-extraction.test.ts
python3 skills/client-repo-setup/scripts/check_claude_md.py .
claude plugin validate .
```

## Conventions

- Write for someone who has never done the task. Give the reason for a rule, because it helps with cases the rule didn't cover.
- Keep `SKILL.md` under 200 lines. Move detail to `references/`.
- A skill that builds or reviews something says what it takes to run in production: failures, alerts, limits, going back a version, and who looks after it.
- Start a description with "Use this" and the situation someone is in, in under 250 characters. All descriptions share a small budget, so the examples and the "use the other skill" notes go under "When to use this" inside the skill. No colon followed by a space, since that breaks the YAML.
- After changing descriptions, run `python3 tests/loading/run.py`. It asks real sessions which skill loads. It costs a few cents, so it isn't in CI.
- Don't write prices, limits or model names from memory. Tell the reader to look them up.
- Examples in a skill must not match its test case, or the test gives away the answer.
- Results go in `docs/test-results.md`, including the unflattering ones. Don't claim a test that didn't happen.

## Done means

- The commands above pass
- A changed script has a test in `tests/test_scripts.py`, and a new one is added to `tests/test_bad_input.py`, which feeds damaged files to every script and fails if one is missing
- The README's diagram, stage table, personas and skill list, `docs/what-to-say.md`, `docs/skills-catalog.md` and the artifact registry in `product-engineering-workflow` still match the skills
- `CHANGELOG.md` has a line for it, and the version in `.claude-plugin/plugin.json` matches
