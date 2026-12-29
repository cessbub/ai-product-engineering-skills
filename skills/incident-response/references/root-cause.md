# Root cause analysis

Use this once people are safe and things are working again. The aim is a change that stops this whole kind of problem, and not only this one.

"Root cause" sounds like there's one. There rarely is. Something small went wrong, and several things that should have caught it didn't.

## Three kinds of cause

| Kind | Question | Example |
|---|---|---|
| Trigger | What set it off? | The provider moved "latest" to a new model at 14:00 |
| Underlying cause | Why could that do harm? | We asked for "latest" and not a fixed version |
| Missing safety net | Why did nobody see it? | Evals run on our releases only, and this wasn't one |

Fixing the trigger alone means waiting for the next one. The third kind usually gives the best actions, because a safety net also catches problems you haven't thought of.

## Work through it

1. Start from the timeline, with proof beside each line.
2. State the harm in one sentence, with numbers: "41 guests were told the wrong time between 14:00 and 16:20."
3. Ask why it could happen. For each answer, write the proof, or mark it as a guess. Then ask again.
4. Split when there are two answers. Draw it as a tree and not a chain. Follow the branch for "why didn't we notice?" as well.
5. When an answer is a person, keep going. What did they see, what made it look right, and what would have helped them?
6. Stop at something you can change.
7. Test each cause: take it away in your head, or on a copy. Would the harm still have happened? If yes, it isn't a cause.
8. Look for a match in earlier incidents. The same missing safety net twice is the one to fix.

## Weak and strong actions

| Strength | Kind of action | Example |
|---|---|---|
| Strongest | Make it impossible | Fix the model version by name |
| Strong | Catch it automatically | Run the evals every hour, and stop if the score drops |
| Fair | Make it quicker to notice or undo | An alert, a switch to turn it off |
| Weak | Ask people to remember | Training, a note in the docs, "be more careful" |

Have at least one from the top two. If all the actions are weak, the search stopped too early.

## Signs it isn't finished

- It ends at a person, or at "human error"
- One tidy chain, and nobody disagreed
- It explains why it broke and not why nobody saw it
- The cause was decided in the first ten minutes
- Nothing in it can be checked

Some things stay unknown. Say so, and add what you'd need to record so that you'd know next time.
