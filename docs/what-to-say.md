# What to say

Find your situation, and say the line next to it. Your own words work too. To ask for a role, say "act as my" and its name, such as "act as my data engineer".

## Deciding what to build

| When this happens | Say this | What you get |
| --- | --- | --- |
| Someone asks for a solution, such as a chatbot | "Are we solving the right problem?" | The problem in one sentence, with proof, and what to check first |
| Reviews and support tickets are piling up | "What are customers complaining about?" | The real problems, how many people have each, and what to do |
| You need to know what else people could use | "How do we compare with our competitors?" | What to match, where you could win, what to leave alone |
| A client asks what AI could do for them | "Where would AI help here?" | One pilot to start with, and what not to build |
| You have to choose a tool or build one | "Should we build or buy this?" | Costs, benefits and payback as ranges, and one recommendation |
| There are too many ideas | "What should we build first?" | A ranked list, what to leave out, and the guess that matters most |
| A client call just ended | "Turn this call into tickets" | Tickets with quotes from the call, questions still open, a recap to send |
| You have an idea and need to agree on it | "Turn these notes into a PRD" | Requirements anyone can check, and the questions still open |
| You have a PRD, and a doubt | "Should we build this at all?" | Five hard questions, and a verdict: build, change or drop |
| It's time to build | "Break this PRD into user stories" | Stories with criteria, including the moments people forget |

## Building it

| When this happens | Say this | What you get |
| --- | --- | --- |
| You start or inherit a repo | "Set this repo up for Claude Code" | A `CLAUDE.md` that matches the code, and safe permissions |
| Claude keeps going off track | "How should I work with Claude Code on this?" | A short spec, the right context, small batches, and what it may do alone |
| You aren't sure how to build it | "How should we build this?" | A two-page design with real options and a test plan |
| You have to explain a system on a whiteboard | "Talk me through a system design" | Eight steps in order, rough sums, and what people forget |
| A story is ready to become real | "Build this feature end to end" | Nine steps from requirement to live, fewer for a small change |
| You aren't sure it needs AI, or an agent | "Should this be AI or just code?" | The simplest setup that works, and what would change that |
| You're about to write the first prompt | "How will we know it works?" | Test cases, a baseline to beat, and the right measure |
| You want to predict something from past data | "Predict which customers will leave" | A plan, an honest test, and whether a simple rule does as well |
| Someone is typing numbers out of PDFs | "Pull these fields out of the invoices" | An extractor that shows its source and admits what it can't find |
| People keep asking what's in the documents | "Build a chat over our policies" | Answers with sources, only from what each person may see |
| People keep asking for numbers | "Let managers ask our database questions" | Agreed definitions, and answers tested against the right number |
| Settings on a real device need tuning | "Tune this until it passes" | One measured change at a time, with a log and safe limits |

## Checking and releasing it

| When this happens | Say this | What you get |
| --- | --- | --- |
| You don't know what to test | "What should we test?" | The riskiest gaps first, and how to test the AI parts |
| Someone keeps saying SOLID or DRY | "Does this follow SOLID?" | What each principle means for your code, and when to ignore it |
| A page takes six seconds | "Why is this page slow?" | Where the time goes, the fix, and the number before and after |
| Something fails and you don't know why | "Debug this" | The cause with evidence, the smallest fix, and a test so it stays fixed |
| You've been stuck for an hour | "Rubber duck this with me" | Questions that help you find it yourself |
| It works, and nobody can read it | "Clean up this code" | Easier code that does the same thing, one tested step at a time |
| Someone says it's 95% accurate | "Is that accuracy any good?" | What it misses, what it gets mixed up, and what a constant answer would score |
| You want a second look before merging | "Review this diff before I merge" | What would break, for whom, and the smallest fix |
| The work is done, and not merged | "Open a PR for this" | A clear description, and help until it can be merged |
| Checks are still done by hand | "Set up CI" | Automatic tests and releases, with a way back |
| You're about to install something, or go live | "Is this secure?" | How it could be misused, with proof |
| Someone says it's finished | "Did we build what the spec says?" | Each requirement checked, with proof |
| You want real people to try it first | "Write UAT scenarios" | Everyday situations to test, who to invite, and how to run it |
| Real customer data is coming | "Where does their data go, and what will it cost?" | A map of the data, a fix list, cost and waiting time |
| Launch is on Monday | "Are we production ready?" | Yes or no, and what's blocking it |

## Running it

| When this happens | Say this | What you get |
| --- | --- | --- |
| You'd like to hear about problems before customers do | "What should we alert on?" | A few alerts someone will act on |
| A client asks how reliable it'll be | "Set an SLO for this" | What to measure, a level to aim for, and how much failure is left |
| It broke in production | "Users are getting wrong answers" | The harm stopped first, then the cause, the repair and what to change |
| It's fixed, and could happen again | "Do a root cause analysis" | What set it off, why it could do harm, and why nobody noticed |
| Releases feel slow | "How fast do we ship?" | The five DORA measures, and the slowest step |
| One customer is stuck | "Look into this ticket" | The cause, a reply to send, and a note for engineering |
| Nobody agrees on what success looks like | "What should we measure?" | A few numbers, each with a definition and a warning number |
| Someone wants last week's numbers | "Show me last week's active users" | A checked number, one chart and a short report |
| The AI gives bad answers | "Why does it keep getting this wrong?" | The causes, what to fix first, and tests so it stays fixed |
| The AI is too slow or costs too much | "Can we use a smaller model?" | Setups compared by quality, cost and speed |
| Orders are missing, and nobody knows why | "Some records never arrived" | Which ones, where they got lost, and how to repair it |
| The server bill doubled | "Why is our cloud bill so high?" | What grew, since when, and the smallest fix |
| An import ran twice, or lost rows | "Can I rerun this safely?" | Where data gets lost or doubled, with proof |
| A pod won't start | "Why is this pod crashing?" | The cause with evidence, and a command for you to approve |
| Someone is about to change the servers | "Is this Terraform plan safe to apply?" | What would be deleted, opened up or wasted |

## Working with a client

| When this happens | Say this | What you get |
| --- | --- | --- |
| A project with a client is starting | "Set up this client project" | Who does what, who decides, what could go wrong, and what you need from them |
| It's time for the weekly update | "Write a status update for the client" | The news and the ask in the first line, ready for you to send |
| You're going to be late | "How do I tell them we're late?" | An honest message with a new date and a choice for them |
| Someone important wants the short version | "Explain this to their CEO" | The answer first, three reasons and one decision |
| You took over halfway and nothing's written down | "I'm taking over this project" | What was promised, what's disputed, and one page to agree on |
| They keep asking for small extras | "They want to add something" | What it does to the date and the cost, and a smaller version |
| A decision has been stuck for weeks | "Who decides this?" | One page with a name, a date, the options and what happens if nobody chooses |
| You want to find problems before they happen | "Run a pre-mortem" | The likeliest ways it fails, and what to change now |
| You have an interview, or a case study to write | "Help me tell this as a STAR story" | Your story in your words, and the follow-up questions to expect |

## Keeping track

| When this happens | Say this | What you get |
| --- | --- | --- |
| You open the project and forgot where you were | "Continue where we left off" | What's true, what changed since, and the next step done |
| Someone else, or another AI tool, takes over | "Hand this over" | A note with what's decided, what isn't and where to start |
| The PRD changed halfway | "What's out of date now?" | Everything that was made from the old version |
| Nobody can find anything in the docs | "Set up our docs" | A small set of linked pages, and what's missing |
| You have to present or debug it yourself | "Teach me this code and quiz me" | A walk through the code, and notes on what you can explain |
| You're done for the day | "Wrap up for today" | A short progress file, so tomorrow starts here |
