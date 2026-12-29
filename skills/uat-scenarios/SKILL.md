---
name: uat-scenarios
description: Use this to plan a session where real users try the product. Covers what they should do, who to invite, a script, and situations nobody has thought of.
---

# UAT scenarios

Find out whether the people it was made for can do what they came to do, in the situation they'll really be in.

Other tests ask "does it work?" This one asks "does it work for Amira, at 7am, with a crying toddler and 4% battery?" A feature can pass every automated test and fail here in the first minute.

## When to use this

Use this for "write UAT scenarios", "UAT test cases", "what should we test with users before launch", "user acceptance testing", "test this from the customer's point of view", "what situations haven't we tested", "plan a pilot test", or before a client signs off. Finds missing situations, writes tasks without giving away the answer, and handles AI features that answer differently each time. For automated checks of AI outputs use llm-error-analysis, and for checking code against a spec use implementation-audit.

## 1. Know who and what

Read the PRD, the stories and the acceptance criteria. If there are none, ask what the person should be able to do, and write that down first. Then ask only what you can't find:

- Who will really use it, and who can we get for an hour?
- Where will they be, and on what device?
- What can the test version do? Can we use realistic data without using anyone's real data?
- Who says yes at the end?

## 2. Find the situations

Start from people's lives and leave the feature list closed. For each kind of person, think through:

| Ask | For example |
|---|---|
| Where are they? | On a bus, in a loud kitchen, at a shared computer |
| What else is going on? | In a hurry, interrupted, holding something, upset |
| What do they already know? | First time, back after a month, uses it daily |
| What just changed? | New phone, new rule, someone left the team |
| What went wrong before this? | Wrong order, lost message, forgot the password |
| Who else is involved? | Someone shares the account, or has to approve it |
| What do they need that others don't? | Screen reader, large text, another language, one hand |

Then compare with the stories. Situations with no story are a finding, so report them.

Don't turn a technical condition into a scenario. "Mobile network, 200ms delay" is the background. "Changing tomorrow's order from the bus" is the scenario.

## 3. Write the scenarios

```markdown
### UAT-2. Changing Friday's lunch from the bus

Covers: US-3 AC1, US-3 AC2
Person: a parent of two, on their own phone, not very technical
Situation: 8:10 on Thursday. The school just messaged that Friday is a trip day.
Task: Your younger child won't be at school on Friday. Sort out lunch.
Worked if: the kitchen list no longer has a meal for that child on Friday, and the parent says they're sure it's done
Watch for: do they check it twice? Do they change the wrong child?
Priority: must
Result: not run
```

- The task is a goal in everyday words. Don't name buttons, menus or steps. "Tap Orders, then Edit" tests whether they can read.
- "Worked if" has two halves: what's true in the system, and what the person believes. Someone who succeeded and isn't sure will ring you.
- Cover the common situations first, then the costly ones, then the rare ones.
- Include at least one scenario where the person has made a mistake, and one where the product has.

## 4. Scenarios for AI features

- Run the same task at least three times, or with three people. The answer can change.
- Give people a case where the AI is wrong and looks right. See whether they notice. That matters more than how often it's right.
- Give them a case where it should say it doesn't know, and see what they do next.
- Ask "how sure are you about that answer, and why?" You're looking for trust that matches how good it is. Too much is as bad as too little.
- Let someone correct it, then see whether the correction stuck.
- Judge what it said by whether the person could act on it safely, and leave the exact words out of it.

## 5. Run it

Claude can rehearse a scenario to find dead ends and broken steps. A rehearsal isn't a result. Leave `Result: not run` until a real person has done it, and never write down what a user "would" say.

Give the person running the session this:

- Say: "We're testing this, not you. If something's confusing, that's useful." Ask permission before recording.
- Read the task aloud once. Then stay quiet.
- When they ask "should I press this?", say "what would you expect?"
- Write what they did and said, in their words. Write what you think it means in a separate place.
- Stop if someone gets upset. No test is worth it.

About five people for each kind of user is a good start. It shows you problems, and it can't tell you how many people have each one.

## 6. Record what happened

Fill in the scenario: `Result: pass`, `fail` or `blocked`, with `Run by:`, the date, and what happened. A person who got there with help didn't pass.

Then list the problems:

| Problem | Seen in | How bad | What they did instead | Suggested fix |
|---|---|---|---|---|

- Stops them, or causes harm: fix before launch
- They got there and struggled: fix soon
- A preference: note it

A single person hitting a harmful problem is enough to stop. You don't need a pattern.

## 7. Give the answer

Say which must-have scenarios passed, which failed and which weren't run. "Not run" isn't a pass. The decision to accept belongs to the person named in step 1. Put the evidence in front of them and leave the call to them.

`assets/uat.template.md` has the layout. Save to `docs/product/uat.md`. If the `docs-system` skill is available, its `check_docs.py` shows which acceptance criteria have no scenario, and catches a "pass" with nobody's name on it.

## What to tell the user

The situations nobody had planned for, how many scenarios there are and which must run first, who to recruit, and what you need for the test version. If nothing has been run yet, say that first.
