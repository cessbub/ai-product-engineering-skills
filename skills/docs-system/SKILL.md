---
name: docs-system
description: Use this to set up or organise a project's documentation, find out which requirements have no test, or check if docs are up to date.
---

# Docs system

Give a project a small set of pages that people trust, connected so you can see what's missing.

Documentation rarely fails because there isn't enough. People stop trusting it after one wrong page, and then they ask a colleague. AI makes this easier to get wrong, because it writes ten good-looking pages that nobody checked. So have fewer pages, give each one a job, and make gaps visible.

## When to use this

Use this for "set up our docs", "organise the documentation", "build a documentation structure", "which requirements have no test", "traceability matrix", "are our docs up to date", "nobody can find anything", "write a user guide", or before handing a project to someone else. Also separates what a person decided from what AI filled in. For one PRD use prd-writer, and for CLAUDE.md use client-repo-setup.

## 1. See what exists

List every page, note, wiki and long message people use. For each, find out who reads it, what question it answers, who'd fix it, and whether it's true. Try the instructions in it. Then keep it, merge it, or suggest deleting it. Ask before deleting or moving anything other people use.

## 2. Choose the pages

Start with what the project needs this month. A page with no reader isn't written.

```
docs/
  README.md               the map: every page, who it's for, who keeps it true
  product/
    prd.md                what and why
    user-stories.md       what each person needs to do
    uat.md                whether real people can do it
    decisions.md          what was decided, when and why
  design/                 how it's built, one page for each big choice
  guides/                 how to do things, for the people who use it
  runbook.md              how to run it, fix it and switch it off
```

`assets/docs-map.template.md` is a start for the map, and `assets/decisions.template.md` for the decisions.

A project with one or two people can start with the map, the PRD and the decisions. Add the others when someone needs them. If the project already has a structure that works, keep it and connect it.

## 3. Give each page one job

People come to a page to learn, to do something, to look something up or to understand why. A page that tries all four helps nobody.

| Page | Reader is | Write it as |
|---|---|---|
| Getting started | New, a bit nervous | One path that works, from nothing to a first success |
| How-to guide | In the middle of something | Numbered steps to one goal, starting with a verb |
| Reference | Checking a detail | Short, complete, same layout every time |
| Explanation | Deciding or curious | Why it's like this, and what else was considered |
| Runbook | Worried, possibly at night | Exact commands, what you should see, when to stop |

For a user guide, name each page after what people want to do ("Change an order"), not after the menu. Use the words on the screen. Add a picture only where words are harder, because pictures go out of date first.

## 4. Show what a person decided

Readers, and AI agents, need to know which sentences are a real choice and which are filler. In any page with decisions in it:

- Put decisions in a short block at the top, in the person's own words, with a name and date.
- Don't reword a decision to make it sound better. If it's unclear, ask.
- Everything else explains or adds detail, and can be rewritten freely.
- Something AI added that nobody confirmed is marked "Assumed" until someone does.

```markdown
> Decided by Bea, 22 December: fees stop at 30 pounds. Two customers complained, and we'd rather lose the money than the customer.
```

## 5. Connect them

Give each item a number and link upwards:

- PRD: `- R4 (must): ...`, with `Check:` and `Source:` under it
- Story: `### US-3. ...`, with `Requirements: R4`, and criteria as `- AC1: Given ..., when ..., then ...`
- Test: `### UAT-2. ...`, with `Covers: US-3 AC1` and `Result: ...`

Then run:

```bash
python3 <skill-folder>/scripts/check_docs.py docs --md docs/product/traceability.md
```

The script finds must-have requirements with no story, criteria with no test, links to things that don't exist, vague words, and a "pass" with no name on it. It also checks that every page is on the map and that links between pages work. It works with whichever of the files you have.

A full table doesn't mean the product is good. It means nothing was forgotten by accident.

## 6. Keep it true

- Put docs in the same repo as the code, and change both in the same pull request.
- Each page on the map has an owner, and a date when someone last tried it. "Last edited" doesn't count.
- When someone asks a question the docs should have answered, fix the page, then send the link.
- Delete pages nobody uses. Git remembers.
- Run the script in CI, so a broken link or a lost requirement shows up before it's merged.

## What to tell the user

What's missing that could hurt, such as a must-have with no test. Then which pages you'd delete or merge, what needs a person to confirm, and where the map is. Don't report how many pages you wrote.
