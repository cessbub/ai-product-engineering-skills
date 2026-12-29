# The handoff protocol

How work moves from one role to the next without losing what was decided.

Things get lost at handoffs. The designer knew that one requirement was only a guess. The engineer read it as a fact. With AI agents it happens faster, because a new session knows nothing except what's in the files.

## When to use it

Use it when work moves to another role, another person, another session or another AI tool, and someone will build on it. A typo, a small fix or a quick question doesn't need it.

## Five rules

1. Hand over files, not memories. If it isn't written down, it isn't handed over.
2. The sender checks first. Don't pass on something you wouldn't build on yourself.
3. The receiver reads the files before the summary, then accepts it or sends it back. Silence isn't a yes.
4. One role holds the work at a time. If it's sent back, the sender holds it again.
5. Start fresh at a big handoff. The receiver loads its own skill and the files, and leaves the old conversation behind. For a review this isn't optional, since someone who has heard the excuses can't judge the work.

## What goes from whom to whom

| From | To | What's handed over | Ready when | Send it back when |
|---|---|---|---|---|
| Discovery lead or product researcher | Product designer | The problem, `assessment.md` or the feedback counts | One problem in a sentence, with proof | It's a solution with no problem behind it |
| Product designer | A fresh reviewer | The PRD | Each requirement has a check and a source | There's nothing to challenge, because it's all wishes |
| A fresh reviewer | Product designer | A verdict: build, change or drop | It names the weakest assumption | It only says "looks good" |
| Product designer | Tech lead | The PRD and stories, agreed by a person | Two people would build the same thing | A must-have can't be checked |
| Tech lead | Software, AI or data engineer | The technical design | The data, the failures and the way back are settled | It names tools and not decisions |
| AI engineer | Software engineer | The feature, its evals and the scores | The evals run with one command and beat the baseline | There's a demo and no evals |
| Data engineer | AI engineer or data analyst | Data that's been checked, and what each number means | It can be loaded twice with the same result | Nobody can say where a number comes from |
| Software engineer | Security checker, then independent reviewer | The change, and the output of the tests | The tests ran, and nothing was switched off | "It works on my machine" |
| Independent reviewer | Reliability engineer, or back to the builder | `production-review.md` | Each line has evidence | A "ready" has no proof |
| Reliability or support engineer | Software or AI engineer | `incident.md` or the case, with evidence | The cause is proven, or marked as unknown | It's a guess written as a cause |
| Data analyst | Product designer | The report | The number was compared with a trusted one | It has no definition |
| Anyone | Project lead | What changed, and what the client has to decide | It could be forwarded as it is | It needs explaining |

The client isn't a step in this. Anything that goes to them waits for the user's yes.

## How to do one

1. Finish the artifact. `artifact-registry.md` says what finished means for each skill.
2. Add it to the project's registry, `docs/artifacts.md`. Start from `assets/artifacts.template.md`.
3. Write a note at the top of `docs/handoffs.md`, from `assets/handoffs.template.md`. Most take five lines. "Not decided" and "Assumed" matter most, because nobody can see those in the files.
4. Check it:

```bash
python3 <skill-folder>/scripts/check_handoffs.py path/to/project
```

5. The receiver reads the files, then the note, and answers in the note: accepted, or sent back with the reason.
6. Update the next step in `progress.md`.

## When something changes later

This is where a chain of documents usually breaks. The PRD changes, and the design made from the old one still looks finished.

The registry remembers which version each artifact was made from. When a source changes, the script lists everything built on it. For each one, look at what changed. If it still holds, or once you've fixed it, stamp it:

```bash
python3 <skill-folder>/scripts/check_handoffs.py path/to/project --stamp A3
```

Stamping says "I checked this against the current sources". Don't do it to quiet the script. If the artifact had been agreed by a person, ask them again when its meaning changed.

## Two projects, two sizes

Alone, on something small: skip the note, and keep `progress.md`. On your own with a client, or with more than one AI tool: use the registry for the PRD, the stories, the design and the review, and write a note when you change role. That's usually four to six notes for a feature.
