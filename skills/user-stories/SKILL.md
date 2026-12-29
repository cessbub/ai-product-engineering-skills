---
name: user-stories
description: Write user stories with acceptance criteria that can be tested, covering the moments people forget, such as the first time, no results, no permission, a mistake, a slow connection, and an AI that's wrong or unsure. Use this for "write user stories", "break this PRD into stories", "add acceptance criteria", "Given When Then", "what edge cases are we missing", "is this story ready to build", or when a feature is described only as screens or tasks. Links each story to a requirement so nothing is lost. For the requirements themselves use prd-writer, and for tests real people run use uat-scenarios.
---

# User stories

Describe what a person needs to get done, small enough to build in a few days and clear enough that two people would agree when it's finished.

A story isn't a task with "As a user" in front. If it says how the screen looks or which table changes, it has skipped the reason, and nobody can suggest something better.

## 1. Walk through the whole journey

Before writing any story, list the steps a person takes from the moment the need appears to the moment they can forget about it. Start earlier and end later than the feature does: a parent's lunch order begins with a crumpled note in a bag, and ends when the child eats.

Put the steps in a row. Under each, list what people do, where they are and what could go wrong. The stories come from this map, and gaps in it are easy to see.

## 2. Write the stories

Use this form, so stories can be linked to requirements and tests:

```markdown
### US-3. Change an order after a change of plan

As a parent, I want to change Friday's lunch from my phone, so that my child isn't given food they can't have.

Requirements: R4, R5
Priority: must
Notes: many parents do this on a bus, one-handed

- AC1: Given it's before the cut-off, when I change the meal, then the kitchen list shows the new meal and I see it confirmed
- AC2: Given the cut-off has passed, when I open the order, then I see that it's closed and how to reach the kitchen
```

- Name a real role. "User" hides the fact that a parent and a cook need opposite things.
- "So that" is the reason. If you can't finish it without repeating the want, ask why.
- Leave the design out. Write "I see it confirmed", and let the designer choose how.
- If the reason is only technical, it's a task. Write it as a task.

## 3. Write criteria someone can check

Each one has a starting point (given), one action (when), and a result the person can see (then).

- One action per criterion.
- Use real values: "3 children", "11:59 on Thursday".
- Avoid words that can't be checked: quickly, properly, correctly, easily.
- Two to six per story. More than that means it's two stories.

A weak one: "The system filters orders correctly." A strong one: "Given I have 3 children and 1 has no order for Friday, when I open Friday, then that child is listed first as missing."

## 4. Look for the moments people forget

Go through this list for every story. Add a criterion when it matters, and skip it when it doesn't.

| Moment | Ask |
|---|---|
| First time | What do they see before there's any data? |
| Nothing found | What can they do next? |
| Too much | 1 item, 30 items, 3,000 items? |
| Mistake | Can they undo it, and for how long? |
| No permission | What do they see, and does it reveal anything? |
| Two at once | Two people, two tabs, or tapped twice? |
| Bad connection | Did it save, and how do they know? |
| Interrupted | They come back an hour later. What's still there? |
| Time | Cut-offs, time zones, weekends, holidays? |
| Different bodies | Screen reader, keyboard only, large text, one hand, bright sun? |
| Different words | Another language, a long name, an accent in a name? |

When AI is involved, add these:

| Moment | Ask |
|---|---|
| It's unsure | What does the person see, and what can they do? |
| It's wrong and looks right | How would they notice? |
| It's corrected | Is the correction kept, and does it change anything else? |
| It's slow | What happens in the meantime? |
| It says something different each time | Does that matter here? |
| It shouldn't answer | Who does the person go to? |

## 5. Make them the right size

A good story can be shown to someone when it's done. When one is too big, split it so that each part still helps someone:

- the normal case first, then the exceptions
- one kind of person, then the next
- one kind of input, then the others
- do it by hand behind the scenes first, then automate it
- see it first, then change it

Don't split into "the screen", "the API" and "the database". None of them helps anyone alone.

Check each story: can it be built without waiting for another, would someone miss it, and could a tester start from it?

## 6. Check nothing was lost

Every `must` requirement needs at least one story, and every story needs a requirement. A story with no requirement is either a gap in the PRD or something nobody asked for. Ask which.

If the `docs-system` skill is available, run its `check_docs.py`. It finds requirements with no story, criteria that aren't in the right form, and vague words.

## Where it goes

Save to `docs/product/user-stories.md`, or where the project keeps them. `assets/user-stories.template.md` has the layout. When there are more than about 15, use one file per area. Don't create tickets in a tracker until the user says so.

## What to tell the user

How many stories, which one to build first and why, requirements that have no story yet, and any question that changes a criterion. If you added a moment nobody mentioned, say which, because it's extra work they should choose.

## Next

`uat-scenarios` turns the criteria into tests real people can do. `technical-design` decides how to build them.
