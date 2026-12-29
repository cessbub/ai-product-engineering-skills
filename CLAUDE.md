# AI product engineering skills

A Claude Code plugin with seven skills for building AI products. People read the skills on GitHub as well as running them, so the writing matters as much as the scripts.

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
| Script | Counting and checking that shouldn't be left to the model | `scripts/` inside a skill |
| Reference | Detail read only when needed | `references/` inside a skill |
| Example project | Broken on purpose, for trying the skills | `examples/invoice-intake/` |

Deliberate choices that can look like mistakes:

- The bugs in `examples/invoice-intake/` are planted. Don't fix them. The answer list is in `examples/README.md`.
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
- Start a description with what the skill does, then the words people really type. No colon followed by a space inside it, since that breaks the YAML.
- Don't write prices, limits or model names from memory. Tell the reader to look them up.
- Examples in a skill must not match its test case, or the test gives away the answer.
- Say what was tested and what wasn't. Results go in `docs/test-results.md`, including the unflattering ones.

## Done means

- The commands above pass
- A changed script has a test in `tests/test_scripts.py`
- The README table still matches the skills
