---
name: client-repo-setup
description: Use this to write or repair a CLAUDE.md, set up a repo for Claude Code, or when Claude keeps forgetting or ignoring the project's rules.
---

# Client repo setup

Write down what someone would get wrong on their first day in this repo, and check that it's true.

`CLAUDE.md` is loaded into every session, so each line costs attention. A line belongs there if leaving it out would cause a mistake. Anything Claude can see by opening the code doesn't need repeating.

## When to use this

Use this when starting a new client or product repo, when someone says "write a CLAUDE.md", "set up Claude Code for this project", "Claude keeps forgetting our rules", "Claude ignores my CLAUDE.md", "onboard me to this repo", or when a CLAUDE.md has grown too long or out of date.

## 1. Look before writing

Read the README, the package scripts, the folder layout, the database schema or migrations, the tests, the CI file and the last twenty or so commits if there's a git history. If there's a brief, tickets or an old `CLAUDE.md`, read those too.

Run the commands you plan to list. A command that fails goes in as a known problem, or not at all.

Then find out whether Claude can work here at all. Two things matter, and one can't make up for the other:

- Can it tell whether something worked? There's one command for the tests, sample data that's safe to use, and errors it can read. If the only way to check is to click around, set up a small test first.
- Can it reach what it needs? Look for settings that exist only in a web dashboard, steps someone does by hand, and systems with no command line, API or export. List each in `CLAUDE.md` with who can do it, and suggest moving settings into files where the service allows it.

## 2. Ask only what the repo can't tell you

Usually that's the business side. Ask up to five questions, such as:

- Who uses this, and what are they trying to get done?
- What must never happen? A wrong payment, a leaked record, an email to the wrong person.
- What did the client rule out, and why?
- What data in here is real?
- What needs a person's yes: deploying, running migrations, spending money, sending messages?

If nobody can answer now, write the gap into the file as an open question.

## 3. Write CLAUDE.md

Start from `assets/CLAUDE.template.md`. It has the three things a session can't work out alone:

- Business requirements: what the product is for, the rules it can't break, what's out of scope
- Architecture: how data moves, which part owns what, and the choices that look odd but are deliberate
- Conventions: only the ones a linter doesn't catch

Write rules someone can follow or break. "Write clean code" can't be checked. "Money is stored in cents as an integer" can. Give the reason when it isn't obvious, because a reason helps with cases the rule didn't foresee.

Fill in "Done means" with checks someone can run. `ai-assisted-coding` has a list to start from, and explains what belongs in this file and what belongs in a message.

Keep this week's work out of it. What's done, what's next and what was assumed goes in `progress.md`, which `product-engineering-workflow` writes and checks. If the project won't use one, remove that line from the template.

Aim for under 150 lines. Move detail into `docs/` and link it with when to read it: "Before changing the schema, read `docs/data-model.md`". For a rule about one folder, put a small `CLAUDE.md` in that folder.

### If the team uses more than one AI tool

When one person uses Claude Code and another uses Cursor or Codex, each tool follows its own rules and the code starts to look like five people wrote it. Keep one file they all read:

- Put the shared rules in `AGENTS.md`, which many coding tools read.
- Make `CLAUDE.md` start with the line `@AGENTS.md`, which imports it, and add only what's special to Claude Code below. Write that line as plain text. Inside backticks it isn't imported.
- Don't keep two copies. They drift within a week.
- Check in each tool that the rules really loaded. Tools change how they find these files, so look at their current docs.

Pass work between tools with files and not with chat. The handoff protocol in `product-engineering-workflow` works for that.

## 4. Turn the important rules into checks

A written rule can be missed. If breaking it would hurt, make the computer hold it: a database constraint, a test, a lint rule, a CI step or a Claude Code hook. Then shorten the line in `CLAUDE.md` to say where the check is.

Leave out sections that don't apply, such as Production for a script one person runs.

For a project with real users, check these exist and add what's missing, with the user's agreement:

- CI runs the tests, lint, type check and build on every pull request, and the main branch can't be changed without it passing
- `.env.example` lists every setting with a fake value, and real ones are kept out of git
- the versions of the language and packages are fixed by a lock file
- a runbook says how to deploy, go back, turn it off and read the logs, and someone has followed it once

## 5. Set permissions

Copy `assets/settings.template.json` to `.claude/settings.json` and edit it for the project's real commands. Allow the safe ones that run often, such as tests and lint. Ask before anything that deploys, changes a shared database or spends money. Deny reading secret files.

The template blocks `.env` files at any depth and leaves `.env.example` readable. The order of those lines matters, because `!` only opens what an earlier line closed. It allows plain `git diff` and not every form of it, since some forms can print any file.

These settings reduce accidents. They aren't a security boundary, so keep production keys off the machine altogether. Check the current Claude Code docs for the rule format before adding anything unusual.

Show the user the settings before saving them, and don't loosen existing ones without asking. If nobody is there to say yes, put them in your report and don't save them.

## 6. Check it

```bash
python3 <skill-folder>/scripts/check_claude_md.py path/to/repo
```

The script finds file paths and package scripts named in `CLAUDE.md` that don't exist, leftover template text, and files that have grown too long. Run it again whenever the repo changes shape, or add it to CI.

Then test the file itself: start a fresh session and ask for a small, real task. Whatever Claude gets wrong or has to ask is what's missing.

## Keeping it alive

- When Claude makes a mistake twice, add the rule that would have stopped it, or better, the check.
- When a decision changes, replace the old line. Two versions of a rule are worse than none.
- Date the decisions that might change.
- Delete lines that no longer prevent anything.

## What to report

What Claude can and can't check or reach here, what you wrote, which commands you ran and what happened, what you assumed, and the open questions with who can answer them.
