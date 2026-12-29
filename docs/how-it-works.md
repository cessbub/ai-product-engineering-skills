# Harness architecture

You talk to Claude in plain words. Claude picks the skill that fits, does the work in your project, and small scripts check the parts that shouldn't be taken on trust.

![Harness architecture: human, agent, skills, checks, and project and tools, with an independent reviewer beside them](../assets/harness-light.svg)

## Who does what

| Part | Its job | What it must not do |
|---|---|---|
| You | Set the goal, make the calls that need judgment, approve anything that can't be undone | Have to remember skill names |
| Claude | Choose a skill, do the work, ask about what it can't know | Send, deploy, delete or spend without a yes |
| Skills | Hold the steps, the common mistakes and what "done" means | Hold facts about your project |
| Checks | Count, compare and look things up, the same way every time | Judge whether the idea is good |
| Reviewer | Say whether finished work holds up | Fix it, or take the builder's word for it |
| Project files | Remember what's true and what's next | Be believed when they're out of date |

## Agent personas

![How each agent helps build an AI product: plan, design, build, test, an independent review, deploy and maintain](../assets/agents-light.svg)

Most [personas](../skills/product-engineering-workflow/references/personas.md) are the same Claude with different skills loaded, in the same conversation. Nothing to deploy or connect. That works because these roles need to hear from you as they go.

The independent reviewer is different, and is a [separate agent](../agents/independent-reviewer.md). It starts with none of the conversation, so it hasn't heard why the shortcuts were fine. It isn't given the tools for editing files. It can still run commands, so it's told to work on a copy. That's an instruction and not a lock.

## How work moves between roles

Roles pass files, not memories. The sender says what's decided, what isn't and what was assumed. The receiver reads the files first, then accepts them or sends them back. The [handoff protocol](../skills/product-engineering-workflow/references/handoffs.md) has the details, and the [artifact registry](../skills/product-engineering-workflow/references/artifact-registry.md) says when each skill's work counts as finished.

A script compares versions, so a design made from an old PRD is found. It can't tell if the content is right. A person or the reviewer has to.

## Can Claude work in your project?

Two things decide how much any of this helps, and if one of them is missing the other can't make up for it.

1. **Can Claude tell whether it worked?** There's a command that runs the tests, sample data that's safe to use, and errors it can read.
2. **Can Claude reach what it needs?** Settings are in files, and other systems have a command line, an API or an export. Something that only exists as a button in a web page is invisible to it.

`client-repo-setup` checks both and lists what's missing.

## Where the idea came from

The layers and the roles come from [enterprise-harness-engineering](https://github.com/addxai/enterprise-harness-engineering), which describes a company-wide version with about 100 skills. Theirs goes from person to agent to skill to tool. I added the checks, the project's memory and the separate reviewer, because on small teams nobody else is there to catch a mistake.
