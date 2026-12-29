---
name: ai-assisted-coding
description: Build software with Claude Code or another coding agent and stay responsible for the result, using a short spec, the right context, a plan, small batches, tests first, clear limits on what the agent may do alone, a separate review and a definition of done. Use this for "how should I work with Claude Code", "spec-driven development", "write a spec before coding", "context engineering", "plan, implement, verify", "Claude keeps going off track", "the change is too big to review", "did the AI cheat on the tests", "what's our definition of done", or "how do I trust AI code". For taking one feature through every step to live use ship-a-feature, and for writing CLAUDE.md use client-repo-setup.
---

# AI-assisted coding

Let the agent do the typing. You keep the decisions, and your name is on the result.

An agent writes code faster than anyone can read it. So the slow part moves: saying clearly what you want, and finding out if you got it. Most of this skill is about those two.

## 1. Choose how much of this you need

| The change | Do |
|---|---|
| You could describe the exact edit in a sentence | Ask for it, look at the diff, run the tests |
| A normal feature or fix | A short spec, a plan, small batches, review |
| Money, permissions, personal data, deleting, or something you've never built | All of it, and read every line of the risky part yourself |
| An experiment you'll throw away | Play. Then really throw it away. |

## 2. Write the spec first

Spec-driven development means agreeing on what it should do before anyone writes code. The agent fills every gap in your request with a guess, and the guesses look just like decisions.

Use `assets/spec.template.md`. One page is enough. The most useful parts are two or three examples with real values, what it must never do, and what's out of scope.

- Have the agent interview you: "Ask me what you'd need to know, one question at a time." Answer, then have it write the spec.
- Read it yourself, slowly. A mistake here costs a minute now and an afternoon later.
- Save it in the repo. When you change your mind, change the spec first and the code second.

If `prd-writer` or `user-stories` already made one, use that.

## 3. Give it the right context

Context engineering is choosing what the agent sees. Too little and it guesses. Too much and it loses the important part, since results get worse as the conversation fills up.

| What | Where it belongs |
|---|---|
| True for the whole project: rules, commands, odd choices | `CLAUDE.md`, kept short |
| Where the work stands | `progress.md` |
| For this task: the spec, the two or three files that matter, an example to copy | Your message |
| Needed sometimes: long guides, schemas | A file it's told to open when needed |
| Secrets, real customer data, whole logs | Nowhere. Give it made-up data and the lines that matter. |

- Point to a pattern: "Do it the way `orders.ts` does." One good example beats a page of rules.
- Start fresh for each new task. An old topic still in the conversation pulls at the new one.
- Before you stop or start fresh, have it write down what was decided and what's next.
- If you've corrected the same thing twice, stop correcting. Start again with a better first message, and put the rule where it'll be seen.
- For wide searching, send a separate agent and take back only the answer.

## 4. Plan, implement, verify

**Plan.** Ask for a plan with no code: which files change, in what order, what could go wrong, and how each step will be checked. Read it. Changing a plan takes seconds. Look for files you didn't expect, new packages, and steps nobody asked for.

**Implement.** One step at a time. If reality differs from the plan, it stops and says so.

**Verify.** Give it something that answers yes or no: a test, a command, a screenshot to compare. Without that, you're the only check. Then ask for evidence, not for a verdict. "Show me the command and its output" works. "Are you sure?" gets a yes.

Look at the real thing yourself at least once, the way a user would.

## 5. Keep batches small

One purpose for each change, and commit when it works. A reviewer can hold about 400 changed lines in their head. After that, they skim.

- Tidying and new behaviour go in separate changes.
- If a batch goes wrong, throw it away and ask again with what you learned. That's often quicker than repairing it.
- When the agent offers extra improvements, write them down for later.

Before you review a batch, run:

```bash
python3 <skill-folder>/scripts/check_change.py --base main
```

It measures the change and points at things agents do quietly: tests switched off, fewer checks than before, warnings silenced, errors swallowed, new packages, no test at all. Each one can be fine. You decide.

## 6. Tests before code

A test turns a requirement into something the agent can't talk its way around. Agree on the tests, see them fail, then have it write the code, then tidy. That's red, green, refactor, and `testing-strategy` explains it.

Say this plainly: "Don't change the tests to make them pass." If one is wrong, that's a separate conversation.

Every bug you fix gets a test that stays. It matters more here, because an agent can bring back an old bug without knowing it was ever there.

## 7. Decide what it may do alone

| The agent | For example |
|---|---|
| Goes ahead | Reading, running tests, editing files on a branch |
| Does it, and shows you | Adding a package, changing a test, changing settings |
| Asks first | Pushing, deploying, migrations, sending anything, spending money, deleting data |
| Never does it | Handling real passwords or keys, approving its own work, turning off a safety check |

Ask it to say how it knows, for anything you'll rely on:

| It says | Means | You |
|---|---|---|
| I checked | It ran it or read it, and can show you | Look at the proof |
| I worked it out | It follows from something it read | Fine if it's easy to undo |
| I'm guessing | Nothing backs it up | Get it checked first if it's hard to undo |

Don't ask for a percentage. "85% sure" sounds measured, and nothing was measured.

Put these in the permission settings where you can, because a written rule can be missed. `client-repo-setup` shows how.

Say yes to what you've read. If you're clicking yes without looking, change the setup: allow the harmless things, so that the questions left are worth your attention.

## 8. Have someone else review it

Whoever wrote the code has already heard the reasons for every shortcut, and that includes an agent. So start a fresh one, and give it the diff and the spec only. Use `review-changes` for a diff, `implementation-audit` against a spec, or the `independent-reviewer` agent before going live. Leave out your own opinion.

Then read the part that could hurt someone yourself. An agent's review adds to yours. It doesn't replace it.

## 9. Say what done means

Agree on this once and keep it in `CLAUDE.md`:

- It does what the spec says, and someone has seen it do that
- Tests cover the new behaviour and the edges, and all of them pass
- Lint, types and build pass, with nothing switched off
- Someone who didn't write it has reviewed it
- You can explain how it works and what happens when it fails
- Docs, settings and `progress.md` match
- It can be undone

"The agent says it's finished" isn't on the list.

## 10. Make sure you understand it

Explain the change aloud, line by line, to a colleague, a rubber duck or an empty chair. Where you say "and then it somehow", you've found the part to read again. If you can't explain it, don't merge it. `teach-me-the-code` can quiz you.

## When it goes wrong

| You see | Do |
|---|---|
| It goes round in circles on one bug | Stop. Use `debugging`, and start a fresh session with only the facts. |
| It says "fixed" and it isn't | Give it a command that shows the failure |
| It invents a function or a package | Have it open the docs or the installed code. Check that a package is real before installing it, since a made-up name can be registered by someone bad. |
| It changes files you didn't mention | Narrow the task, and name what it mustn't touch |
| It forgets a rule | Is the rule in `CLAUDE.md`? Is that file too long? Can a check hold it? |
| The code works and nobody would write it that way | `clean-code`, as a separate change |

To run several at once, give each its own git worktree. `ship-a-feature` has a page on it. Two is plenty until you can review both properly.

## What to tell the user

What's built and the evidence for it, what you decided without asking, what you left out, and which part they should read themselves. If the check script found something, say what and why it's there.
