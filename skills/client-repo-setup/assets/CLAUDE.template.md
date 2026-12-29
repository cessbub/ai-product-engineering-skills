# [Project name]

[One or two sentences: what it does and who uses it.]

Read `progress.md` first for where the work stands, and update it before you stop.

## Business requirements

- Goal: [what the user or client is trying to get done]
- Must never happen: [the mistake that would really hurt, and what stops it]
- Out of scope: [what was ruled out, and why]
- Real data: [what in this project is real, and where it may and may not go]

## Architecture

[Three to six lines on how data moves, from what starts it to where it ends up.]

| Part | Job | Where |
|---|---|---|
| [name] | [what it owns] | `[path]` |

Deliberate choices that can look like mistakes:

- [Choice, the reason, and the date]

## Commands

```bash
[command]   # [what it does]
```

## Conventions

- [A rule the linter doesn't catch, with the reason if it isn't obvious]

## Production

- Runs on: [where, and whose account]
- Deploy and go back: [the commands, or a link to the runbook]
- When it breaks: [where the logs are, who gets the alert]

## Ask first

- [Deploying, migrations on shared databases, sending messages, spending money]

## Done means

- [The commands that must pass, with nothing switched off]
- [New behaviour has a test, and someone has seen it work]
- [Someone who didn't write it has reviewed it]

## Outside the repo

- [A setting or step that lives only in a dashboard, and who can change it]

## Known problems

- [What's broken, how to see it, and the date. Delete the line when it's fixed.]

## Read when needed

- Before [kind of change], read `[docs/file.md]`

## Open questions

- [Question, and who can answer it]
