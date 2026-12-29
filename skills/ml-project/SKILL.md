---
name: ml-project
description: Use this when a model is trained on your own data, such as predicting churn, demand, fraud or prices. Also for overfitting, or a model that's great in testing and bad in production.
---

# ML project

Get a prediction someone will act on, that works on data the model has never seen.

Most of these projects fail outside the model. The prediction arrives too late to use, the training data contained the answer, or nobody changed what they do.

## When to use this

Use this for "predict which customers will leave", "forecast demand", "train a model on our data", "is it overfitting", "great in testing and bad in production", "do we need more data", "learning curve", "CRISP-DM", or "review this notebook". For features built on an existing language model use ai-approach, and for scoring labels use eval-driven-development.

## 1. Check that you need to train something

- Can a rule or a sorted list do it? "Customers who haven't ordered in 60 days" is a churn model that everyone understands.
- Is the input text or images? Try an existing model first, with `ai-approach`.
- Are there enough past examples with a known result? For tables, a few hundred of the rarer result is a sensible minimum to start, and more is better.
- Will the future look like the past? If prices, rules or customers just changed, old data teaches the wrong lesson.

## 2. Say exactly what you predict

Most messy projects never wrote this down. Fill in one sentence:

> On [date], using only what's known by then, predict if [event] happens within [days].

Say you're predicting who stops a gym membership: "On the first of each month, using only what's known by then, predict if an active member cancels, or doesn't pay, within the next 30 days."

Settle these with whoever will use it, and write down the answers:

| Question | In the gym example |
|---|---|
| What counts as the event, exactly? | A cancellation, or a payment that's 15 days late. A pause doesn't count. |
| How far ahead is useful? | 30 days, because calling takes a week and an offer takes two |
| What's one row? | One member on one date. The same member appears once for each month. |
| Who's left out? | Members in their first month, staff, and people who already gave notice |
| When is the answer known? | 45 days later: 30 days, plus the 15 a late payment may take. So the last month and a half can't be used for training yet |

If the export only shows today's state, you can't tell what was known on an earlier date. Ask for history, such as changes with dates. If there's none, start saving a copy each week now, and say that the project waits for it.

Then count how often the event happens. If it's 3 in 100, a model that always says "no" is right 97% of the time, so never report accuracy alone. If you change the balance to help training, do it in the training part only, and test on the real mix.

## 3. Work in this order

These are the six phases of CRISP-DM. Going back is normal. Skipping the first two isn't.

| Phase | Settle this | Move on when |
|---|---|---|
| Business understanding | Who does what differently because of the prediction, when they need it, and what each mistake costs | You can finish "When the score is high, [person] will [action] by [time]" |
| Data understanding | What each column means, when it's filled in, what's missing, who's left out | You've looked at raw rows, and counted the results |
| Data preparation | How to split it, clean it and avoid leaks | One command rebuilds the training data |
| Modelling | A baseline, then the simplest model, then others | It beats the baseline on data it hasn't seen |
| Evaluation | Whether it's good enough for the action, for each group of people | The owner says yes, seeing its mistakes |
| Deployment | How predictions reach people, who watches it, when to retrain | It ran beside the old way, and the numbers held up |

## 4. Split the data honestly

Do this before looking for patterns.

- Predicting the future? Train on earlier dates and test on later ones. A random split lets the model peek.
- Several rows for one person? Keep each person on one side of the split.
- If those two clash, dates win when you're predicting the future, because that's how you'll use it. Then also show the score for people who weren't in the training part, to see if it only knows the regulars.
- Three parts: one to train, one to choose between models, and one you open once, at the end.
- Learn averages, scales and fill-in values from the training part only.

Then look for leaks. A leak is a column that wouldn't exist yet when you need the prediction. "Cancellation reason" predicts leaving perfectly, because it's filled in afterwards. For each strong column, ask when it was written. A score that seems too good is a leak until you've shown it isn't.

## 5. Start with a baseline

For a number, use last week's value or the average. For a yes or no, use the most common answer and the best simple rule. Then try a plain model, such as linear or logistic regression, before anything heavier. If a complicated model wins by a hair, take the plain one, because someone has to explain it.

For yes or no results, use the matrix, precision and recall in `eval-driven-development`. For numbers, use the average size of the error in real units, and look at the worst days too.

## 6. Choose the cut-off

A model gives a score, and someone has to act on it. Turn one into the other before you judge the model:

- If the limit is people's time, count from there. The team can call 50 a week, so take the 50 highest scores.
- If it's money, compare what a miss costs with what a false alarm costs. When a miss costs ten times as much, keep going down the list until the next group has about ten false alarms for each one you catch. That's where it stops paying.
- Choose it on the middle part of the data, and check it once on the last part.

Report precision and recall at that cut-off: "of the 50 we'd call each week, about 20 would have left. We'd find 20 of the 45 who leave." `classify_report.py` in `eval-driven-development` shows the cut-offs side by side with `--positive leaves --top 50`.

## 7. When it isn't good enough, find out which way

Compare the error on the training data with the error on unseen data. Bias means it's too simple to see the pattern. Variance means it memorised its examples.

| Training error | Unseen error | It's | Try |
|---|---|---|---|
| High | About as high | Too simple (high bias) | Better columns, a more flexible model, fewer limits on it. More rows won't help much. |
| Low | Much higher | Memorising (high variance) | More rows, fewer columns, a simpler model, stronger limits |
| High | Much higher | Both | Better columns first, then more rows |
| Low | Low, and bad in real use | Tested on the wrong data | Look for a leak, or a change since the data was collected |

"High" compared with what? Use how well a person does it, or the baseline. When people assigned the labels, check how often two of them agree. If it's only 85%, the labels themselves are doubtful, so distrust a much higher score and fix the definition first. This doesn't apply when the answer is something that happened, such as a customer leaving.

To find out if more data would help, train on a quarter, half, and all of it, and plot both errors. If the gap is still closing at the end, more rows will help. If both lines are flat, they won't.

Making a model more flexible usually lowers bias and raises variance. You're looking for the lowest error on unseen data, and not for zero error in training.

Change one thing at a time, and write down each try with its date, the version of the data, what changed and the score. After fifty tries on the same check data, the best one is partly luck. That's why the last part stays closed.

## 8. Check it before people rely on it

- Compare its mistakes across groups, such as region, age or new customers. An average can hide one group it fails.
- Is any column a stand-in for something you mustn't use, such as a postcode for ethnicity? For decisions about credit, jobs, housing or health, ask their legal or compliance person before building.
- When it says 80%, does it happen about 80% of the time? This matters if people act on the percentage.
- Show the reasons with the score, and say that they're what the model used. They aren't causes.
- Does acting on it work? A good churn score with a useless offer saves nobody. Keep a small group untouched, so you can tell.

## 9. Run it

- Predictions are made with the same code as the training data. Two versions drift apart.
- Watch the inputs, the share of high scores and, once known, the real results. Results can take months, so watch the inputs meanwhile.
- Decide when to retrain, and test the new model against the old one on recent data before you switch.
- The model changes its own future data. If you call everyone it flags, you'll stop learning who'd have left anyway.
- Keep the last version, and know what people do when there's no score.

`pipeline-review` covers the data going in, and `production-watch` covers alerts.

## Write it up

Use `assets/ml-report.template.md`. It has the target, the split dates, the baseline next to the model, the results at the cut-off, the runs and the limits.

## What to tell the user

Whether it beats the baseline on unseen data, and by how much in terms of the action: "of the 100 customers you'd call each week, about 40 would have left, against 15 if you picked at random". Then what's holding it back, the next thing to try, and what you didn't check. If a rule does as well, recommend the rule.
