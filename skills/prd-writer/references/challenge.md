# Challenge a PRD before anyone builds it

The most expensive mistake is building the wrong thing well. This is the cheapest moment to find out, so spend half an hour trying to talk yourselves out of it.

Someone who didn't write the PRD does this: a colleague, or a fresh agent that gets only the PRD and its sources. The writer already believes in it.

Do it for anything that takes more than about a week, touches money or personal data, or is hard to undo. Skip it for small things.

## Five questions, in order

1. **What happens if we don't build it?** Find proof that people have this problem now: what they did, paid or complained about. "They'd love it" isn't proof.
2. **What's the plainest thing that would do?** A form, a changed step, a feature in a tool they already have. Say exactly why that isn't enough.
3. **What does it cost after launch?** Who looks after it, what it adds to every later change, what people have to learn. PRDs list benefits and forget this.
4. **Which requirement is really a guess?** Name the one that hurts most if it's false. One, because a list of ten lets everyone pick the easy ones. Then give the cheapest way to check it.
5. **If nobody uses it, how do we take it back?** Easy, such as a switch. Hard, such as data to move back. Or not at all, such as a promise to customers. If it isn't easy, someone has to say yes knowing that.

For an AI feature, ask one more: when it's wrong, who finds out, and how?

## Give a verdict

```markdown
# Challenge: [PRD, and its version]

**Verdict:** [build, change or drop]
**Because:** [one sentence]

**Weakest assumption:** [what], proof today: [none, weak or good]. Check it by [cheapest test].
**Plainer option:** [what, and why it isn't enough, or why it is]
**Cost after launch:** [who, how much]
**Undo:** [easy, hard or impossible, and why]

**Has to change first:** [only for "change": the exact lines]
```

- Build: nothing here would change the plan.
- Change: name the lines. The writer changes them, and the challenge is looked at once more.
- Drop: say what would have to be true to bring it back. A person decides, and not the challenger.

Say what you found plainly, and don't redesign it. Suggesting a plainer option is fine. Working it out is the writer's job. If it holds up, say so in two lines, and don't invent problems to look careful.

One round is normal, and two is the most. After that it's a decision for whoever owns it.
