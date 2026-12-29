---
name: testing-strategy
description: Use this when a project has no tests, too few, or slow and flaky ones, and someone needs to know what to test and how. Covers mocks, TDD and the testing pyramid.
---

# Testing strategy

Catch each kind of mistake once, at the cheapest place that can catch it.

Coverage says which lines ran. It doesn't say whether anything was checked. A useful suite is one where you'd believe a green run enough to release.

## When to use this

Use this for "what should we test", "write a test plan", "testing pyramid", "do this with TDD", "our tests are slow or flaky", "how do I test something that calls an LLM", "set up mocks", "we have no tests", "is our coverage good enough", or before building something risky. For tests with real people use uat-scenarios, for measuring an AI feature use eval-driven-development, and for AI outputs that are already wrong use llm-error-analysis.

## 1. List what could hurt

From the stories and the code, write down what would be worst if it broke: money, permissions, lost or doubled data, the main journey, promises to a client. Test those first and hardest. A settings page nobody opens can wait.

## 2. See what's there

Run the suite. Note how long it takes, what fails and what's skipped. Then check whether the tests can fail: change a rule in the code on a copy and see if one goes red. If nothing does, that rule isn't tested, whatever the coverage says.

## 3. Choose the level

| Level | Use it for | Keep it |
|---|---|---|
| Unit | Rules, sums, dates, edges | Milliseconds each. Most of your tests. |
| Integration, with the real database | Saving, permissions, unique rules, migrations | Seconds. Every place data is written. |
| Contract, with stand-ins for other services | Timeouts, errors, odd replies, retries | One set for each service |
| End to end, in a browser or on a device | The two to five journeys that matter most | Few, because they're slow and break easily |
| Evals | Anything a model wrote or decided | Scored over many cases, with a line it mustn't drop below |
| UAT | Whether real people can do it | Before launch, run by people |

This is the testing pyramid: many quick tests at the bottom, few slow ones at the top. The shape follows from cost. When it's upside down, with nearly everything tested through the browser, the suite is slow, fails at random and can't say what broke.

The shape isn't a target. An app that mostly moves data between a form and a database needs more integration tests than unit tests. Evals sit beside the pyramid, because they give a score and not a pass.

Put each criterion at the lowest level that can prove it. If a browser test finds a rule bug, add a unit test for the rule.

## 4. Test features that use a model

Keep the model out of most tests. Give the code a stand-in and test what happens when the model:

- answers well
- answers in the wrong format, or with nothing
- is slow, times out, or returns an error
- says something the code must refuse

Those are normal tests, and they're quick and free. Whether the real model answers well is a job for evals. They cost money and vary, so run them when a prompt, model or index changes, and compare scores. Don't assert the exact wording.

## 5. Make stand-ins you can trust

- Use the real thing when it's cheap to run locally, such as a database in Docker.
- For services you don't control, record a few real replies, remove personal data, and replay them. Include the ugly ones.
- Check a stand-in against the real service now and then. A stand-in that's out of date makes tests pass while the product is broken.
- Give each test its own data, and create it inside the test. Shared data is the usual reason tests fail at random.
- Fix the clock and random numbers in tests that depend on them.

One command should start everything a new person needs, and tell them when it's ready.

## 6. Write them, test first

Test-driven development is a short loop, repeated every few minutes:

1. Red: write one small test for the next thing it should do. Run it and see it fail, for the reason you expect. A test that has never failed might not be able to.
2. Green: write the least code that makes it pass. Ugly is fine here.
3. Tidy: clean up the code and the test while everything stays green. `clean-code` helps.

It suits rules, sums, bugs and anything with clear answers. It doesn't suit finding out what you want: explore first, throw that code away, then start again with a test. For a feature that uses a model, the same idea is called eval-driven development, and has its own skill, `eval-driven-development`.

When an AI writes the code, agree on the tests first and don't let it change them to get to green. If a test is wrong, that's a separate decision.

Name it after what's true: "a member can't change someone else's booking". When it fails, the name should be enough.

For a bug, first write the test that shows it. It stays, and so becomes a regression test: proof on every run that an old problem hasn't come back. `debugging` covers finding the cause.

## 7. Keep it healthy

- A test that fails at random is worse than none, because people learn to ignore red. Find the cause, or take it out and write down what's no longer covered.
- Run quick tests on every change, and the slow ones before merging. Run a handful of the most important ones right after a release.
- When something breaks in production, ask which level should have caught it, and add it there.
- Delete tests that check how the code is written. They break with every tidy-up and find nothing.

## The plan

```markdown
# Test plan: [feature]

**Worst things that could happen:** [list]

| Requirement or risk | Level | Test | Exists? |
|---|---|---|---|

**Stand-ins:** [service, and how it's kept true]
**Runs when:** [every change, before merge, after release]
**Not tested, and why:** [list]
```

## What to tell the user

The riskiest thing with no test, what you'd write first, how long the suite takes, and what still isn't covered. Don't lead with a coverage number.
