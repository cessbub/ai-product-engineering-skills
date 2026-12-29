# Production checklist

Use this before real people or real data depend on the system. Each line needs evidence: a test, a file and line, a screenshot of a setting, or a command you ran. "The team says so" counts as unknown.

Answer `yes`, `no`, `unknown` or `doesn't apply` with a reason. Lines marked **stop** block a release when the answer is `no` or `unknown`.

**Before line 1:** is this the real thing? If the model, the data source or the sign-in is still a stand-in, say so first. That alone means "not ready". Carry on with the lines that don't depend on it, so the rest can be fixed meanwhile.

## Does it do the job?

1. **stop** The evals run with one command, on cases that include known failures.
2. **stop** Someone who knows the work read real outputs and agreed what error rate is acceptable.
3. Results come from cases nobody tuned on.
4. The evals run again on every change to a prompt, model or index, and a drop blocks the release. A small change is checked against what luck alone would give.

## What happens when it's wrong?

5. **stop** A wrong or missing result reaches a person before it does harm.
6. **stop** A person makes the final call on decisions about someone's money, health, job, rights or safety.
7. Users can tell it's AI where that matters, see its sources, and report a mistake.

## Is the data safe?

8. **stop** You know what personal data is stored, logged and sent, and its owner agreed.
9. **stop** Every request checks who is asking and what they may see, on the server. For a scheduled job, only the right people can open its database, files and logs.
10. **stop** Keys are out of the code, the git history and the browser, and can be replaced quickly.
11. **stop** Text from documents, users and web pages can't make the system take an action or change a value it saves. It doesn't apply if the system can do neither.
12. One person's data can be deleted everywhere, and that has been tried.
13. **stop** Someone did a security check, with `security-check` or a specialist, and nothing serious is open. It covered input that turns into commands (SQL, shell, HTML) and packages with known holes.

## Does it survive a bad day?

14. **stop** Running the same input twice does no harm.
15. **stop** Every outside call has a time limit, and retries stop.
16. Failed work is kept somewhere with the reason, and can be run again.
17. If the model provider is down, users see a plain message or can carry on by hand.
18. Backups exist, and someone has restored one.

## Will someone know?

19. **stop** A named person gets an alert when it stops, fails too often, or doesn't start.
20. Logs let you follow one request from start to finish without showing personal data.
21. Model, prompt version, tokens and time are recorded for every call.
22. Quality is checked after launch: a random sample is read every week by a named person.
23. The business number this was built to change was measured before launch, and someone checks it after.

## Can you control the cost?

24. The cost of one unit of work, and the time 95% of people wait, are measured from real runs.
25. **stop** A limit stops runaway spending, and an alert comes before it.

## Can you release it and take it back?

26. The change went through tests and a review by someone, or a fresh session, that didn't write it.
27. **stop** You can go back to the last version, and someone has tried it. Database changes are included.
28. It starts with a small group or runs beside the old way first.
29. There's a switch that turns it off without a release.

## Can someone else run it?

30. Another person can set it up from the repo.
31. A one-page runbook says how to deploy, go back, turn it off, find logs and who to call.
32. It's agreed who looks after it after launch, and at what hours.

## Verdict

- Any **stop** line that's `no` or `unknown`: not ready. List what would change each one.
- All **stop** lines `yes`: ready for a small group. List the rest with an owner and a date.
- Everything `yes`: ready for everyone.

A prototype with made-up data and no users doesn't need this list. Say so, and use the gates in the main skill.

For a small internal tool, many lines have small answers. A daily spending limit set in the provider's console is a fine answer to 25.
