# How it works

You talk to Claude in plain words. Claude picks the skill that fits, does the work in your project, and small scripts check the parts that shouldn't be taken on trust.

```mermaid
flowchart TB
  you["<b>You</b><br/>decide what matters,<br/>and say yes or no"]
  claude["<b>Claude Code</b><br/>picks a skill, does the work,<br/>asks when it isn't sure"]
  skills["<b>Skills</b><br/>how to do one kind of job well"]
  checks["<b>Checks</b><br/>scripts that count, compare<br/>and look things up"]
  reviewer["<b>Independent reviewer</b><br/>a separate agent that<br/>didn't do the work"]
  project[("<b>Your project</b><br/>code, data, CLAUDE.md,<br/>progress.md")]

  you -- "plain words" --> claude
  claude -- "reads" --> skills
  claude -- "works in" --> project
  claude -- "runs" --> checks
  checks -- "wrong or missing" --> claude
  claude -- "is this ready?" --> reviewer
  reviewer -- "tests a copy" --> project
  reviewer -- "yes or no, with proof" --> you
```

## Who does what

| Part | Its job | What it must not do |
|---|---|---|
| You | Set the goal, make the calls that need judgment, approve anything that can't be undone | Have to remember skill names |
| Claude | Choose a skill, do the work, ask about what it can't know | Send, deploy, delete or spend without a yes |
| Skills | Hold the steps, the common mistakes and what "done" means | Hold facts about your project |
| Checks | Count, compare and look things up, the same way every time | Judge whether the idea is good |
| Reviewer | Say whether finished work holds up | Fix it, or take the builder's word for it |
| Project files | Remember what's true and what's next | Be believed when they're out of date |

## One Claude, several roles

Most roles are the same Claude with a different skill loaded, in the same conversation. Nothing to deploy or connect. That works because these roles need to hear from you as they go.

The reviewer is different, and is a [separate agent](../agents/independent-reviewer.md). It starts with none of the conversation, so it hasn't heard why the shortcuts were fine. It isn't given the tools for editing files. It can still run commands, so it's told to work on a copy. That's an instruction and not a lock.

## Can Claude work in your project?

Two things decide how much any of this helps, and if one of them is missing the other can't make up for it.

1. **Can Claude tell whether it worked?** There's a command that runs the tests, sample data that's safe to use, and errors it can read.
2. **Can Claude reach what it needs?** Settings are in files, and other systems have a command line, an API or an export. Something that only exists as a button in a web page is invisible to it.

`client-repo-setup` checks both and lists what's missing.

## Where the idea came from

The layers and the roles come from [enterprise-harness-engineering](https://github.com/addxai/enterprise-harness-engineering), which describes a company-wide version with about 100 skills. Theirs goes from person to agent to skill to tool. I added the checks, the project's memory and the separate reviewer, because on small teams nobody else is there to catch a mistake.
