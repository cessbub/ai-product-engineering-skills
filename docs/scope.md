# Scope

## What belongs here

A skill has to fix something that went wrong in a real or test session, or that teams running these systems describe in [field notes](field-notes.md). It also has to leave a file or a check behind. Good advice alone doesn't qualify, since Claude already knows most of it.

The skills added in 0.8.0 are an exception. I wanted whole workflows for six more roles, so they came from a list of topics and not from failures. They still have to earn their place, and [test results](test-results.md) says which ones haven't been tested.

## What I left out

| Left out | Why | Where to look |
|---|---|---|
| Annotation apps, and judge prompts for every situation | The basics are in `llm-error-analysis` and `rag-architecture`. The people who teach this go deeper. | [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) |
| Automatic planning, with many agents working at once | `ai-assisted-coding` and `debugging` cover the basics, for one person at a time | [obra/superpowers](https://github.com/obra/superpowers) goes much further |
| Spark, Kafka, dbt and warehouse guides | Each tool needs its own pack | [vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills) |
| Billing, sign-in, email and launch | Belongs with a specific stack | [phuryn/product-engineering](https://github.com/phuryn/product-engineering) |
| Connections to one company's servers, and paid review scrapers | The skills here use the access you already have | [addxai/enterprise-harness-engineering](https://github.com/addxai/enterprise-harness-engineering) |
| A fixed set of stages for every feature | Too heavy for everyday changes, so `ship-a-feature` picks a size first | [hujianbest/harness-flow](https://github.com/hujianbest/harness-flow), or [mattpocock/skills](https://github.com/mattpocock/skills), which it's based on |
| SEO, video and marketing copy, and detailed accessibility or browser speed work | Not part of building the AI product itself | [vshrinath/virtual-product-factory](https://github.com/vshrinath/virtual-product-factory) has a skill for each |
| A penetration test | `security-check` finds common holes, and doesn't replace a specialist | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) has a security skill too |

## What I learned from other repos

I read these in December 2026 and wrote everything here from scratch.

- [phuryn/product-engineering](https://github.com/phuryn/product-engineering) has one entry point that says where the work stands and what comes next. That shaped `product-engineering-workflow`. It also has a public list of rejected ideas, which is where this page comes from. Its rule that a fresh session reviews the code is now one of the gates.
- [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills), and [Hamel Husain's earlier version](https://github.com/hamelsmu/evals-skills), have a person read the outputs first and write what they saw before guessing why. I added both to `llm-error-analysis`.
- My own [grounded-assistant](https://github.com/cessbub/grounded-assistant) is where most of `rag-architecture` comes from: test questions before tuning, a separate test half, and checking the search before the answers.
- [addxai/enterprise-harness-engineering](https://github.com/addxai/enterprise-harness-engineering) explains its layers, treats roles as one agent with different skills, and has a clear catalog. That shaped [how it works](how-it-works.md) and the [catalog](skills-catalog.md). I went the other way for one role, and made the reviewer a separate agent. Seven more skills started from topics in its catalog, and were written from scratch: `prd-writer`, `user-stories`, `uat-scenarios`, `docs-system`, `customer-feedback-analysis`, `technical-design` and `incident-response`. The idea of marking what a person decided comes from its document writing skill. In 0.8.0 I covered the rest of its catalog the same way, as the table below shows.
- *Clean Code* by Robert C. Martin made most of the ideas in `clean-code` well known. The skill has its own wording and examples, and says where I'd stop following the usual advice.
- [hujianbest/harness-flow](https://github.com/hujianbest/harness-flow) saves progress to a file so a new session can continue, lists what the agent assumed, and doesn't let the session that wrote something approve it. All three are now in `product-engineering-workflow`. Its README also shows what to say for each situation, and ours does now.
- [vshrinath/virtual-product-factory](https://github.com/vshrinath/virtual-product-factory) treats every step as a handoff with a file, lists what each skill leaves behind, and attacks a spec before anyone builds it. The handoff protocol, the artifact registry and the challenge in `prd-writer` started there, and so did sharing one set of rules between several AI tools. I changed two things. Theirs finds the next step by which files exist, and a file can exist and be out of date, so ours compares versions. Theirs gives confidence as a percentage, and ours asks how the agent knows, because nobody measured the number.
- [tw93/Waza](https://github.com/tw93/Waza) stays at eight skills on purpose, and asks for a real failure before changing one.
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) keeps test cases for its skills in the repo.
- [vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills) includes examples you can run, which is why there's a broken project to try.

## Their catalog and this one

Every topic in the [enterprise-harness-engineering](https://github.com/addxai/enterprise-harness-engineering) README, and where to find it here. The topics are theirs and the text is mine. Theirs go deeper on one company's setup.

| Their skill | Here |
|---|---|
| dev-workflow | `ship-a-feature` |
| architect | `technical-design` |
| story-craftsman | `user-stories` |
| doc-writing | `prd-writer`, `docs-system` |
| uat-story-writer | `uat-scenarios` |
| testing-strategy, mock-engine | `testing-strategy` |
| code-review | `review-changes` |
| code-submit, gitlab-mr | `pull-request` |
| gitlab-ci, embed-ci-setup | `ci-pipeline` |
| multi-worktree-dev, clean-cache | `ship-a-feature`, in its page on parallel work |
| sentry, sentry-onboarding, grafana, prometheus | `production-watch` |
| k8s-ops, argocd | `kubernetes-ops` |
| sre-agent | `incident-response`, `production-watch` |
| terraform-audit | `infrastructure-review` |
| security-compliance-review, local-security-check, trufflehog-cli | `security-check` |
| voc-analysis, market-analysis | `customer-feedback-analysis`, `market-analysis` |
| datahub-schema-search, superset, dagster | `metric-report`, and `pipeline-review` for the jobs |
| troubleshooting, cs-workspace, sla-alert-analysis | `support-case` |
| firmware-build, instrument-ops | `hardware-tuning` |

## Frameworks, and who they come from

Several skills use well-known frameworks for product and AI work. The explanations, examples and scripts are my own, and the ideas belong to the people below.

### Product and business

| Framework | From | Here |
|---|---|---|
| Jobs to Be Done | Made popular by Clayton Christensen. Tony Ulwick, Bob Moesta and others developed it too, and who was first is disputed. | `problem-framing` |
| 5 Whys | Toyota. A [paper in BMJ Quality & Safety](https://qualitysafety.bmj.com/content/early/2016/09/02/bmjqs-2016-005849.full) explains its limits, which is why the skill asks for branches and proof. | `problem-framing` |
| First Principles | An old idea in philosophy and physics | `problem-framing` |
| Double Diamond | [The UK Design Council](https://www.designcouncil.org.uk/our-resources/the-double-diamond/history-of-the-double-diamond/) | `problem-framing` |
| Opportunity Solution Tree | Teresa Torres, [Product Talk](https://www.producttalk.org/) | `problem-framing` |
| Assumption Mapping | David J. Bland, in [Testing Business Ideas](https://www.strategyzer.com/library/testing-business-ideas-book-summary) | `problem-framing` |
| Desirability, Feasibility, Viability | Common in design thinking, and often credited to IDEO. I couldn't confirm who was first. | `problem-framing` |
| Impact vs. Effort | Common practice, with no single author I could find | `prioritize-work` |
| RICE | Sean McBride at Intercom | `prioritize-work` |
| MoSCoW | Dai Clegg | `prioritize-work` |
| Build vs. Buy, Cost-Benefit Analysis | Common practice | `business-case` |
| North Star Metric | Common in product teams. I couldn't confirm who was first. | `product-metrics` |
| AARRR | Dave McClure | `product-metrics` |
| HEART | Kerry Rodden, Hilary Hutchinson and Xin Fu, in a [2010 paper from Google](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/) | `product-metrics` |

### AI engineering

| Framework | From | Here |
|---|---|---|
| AI vs. deterministic programming | Common practice | `ai-approach`, `technical-design` |
| Prompting vs. RAG vs. fine-tuning | Common practice | `ai-approach` |
| Agent vs. workflow | The difference as described in Anthropic's [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | `ai-approach` |
| Human-in-the-loop | Common practice | `ai-approach` |
| Quality, cost and latency trade-offs | Common practice | `ai-approach` |
| Model cascading | Studied by Lingjiao Chen, Matei Zaharia and James Zou in [FrugalGPT](https://arxiv.org/abs/2305.05176) | `ai-approach` |
| Baseline-first and eval-driven development | Common practice, with no single author I could find | `eval-driven-development` |
| Precision, recall, F1 and the confusion matrix | Standard measures | `eval-driven-development` |
| RAG architecture | See the list of repos above | `rag-architecture` |
| RAG evaluation triad | TruEra, in [TruLens](https://trulens.org/getting_started/core_concepts/rag_triad) | `rag-architecture` |
| Error taxonomy | See the list of repos above | `llm-error-analysis` |
| LLM-as-a-judge | Its habits, such as preferring longer answers, are studied by Zheng and others in [a 2023 paper](https://arxiv.org/abs/2306.05685). Newer models may behave differently, so the skill tests for them. | `llm-error-analysis` |
| Bias-variance trade-off | A classic idea in statistics, explained for neural networks by Geman, Bienenstock and Doursat in [1992](https://mlanthology.org/neco/1992/geman1992neco-neural) | `ml-project` |
| CRISP-DM | [A group of companies](https://en.wikipedia.org/wiki/Cross-industry_standard_process_for_data_mining) in the late 1990s | `ml-project` |

### Software engineering

| Framework | From | Here |
|---|---|---|
| System design framework | Common practice, with many versions | `technical-design` |
| C4 model | [Simon Brown](https://c4model.com/) | `technical-design` |
| 12-Factor App | [Heroku](https://12factor.net/), first presented by Adam Wiggins | `technical-design` |
| Architecture decision records | Michael Nygard, in 2011. [Martin Fowler's page](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html) is a good summary. | `technical-design` |
| SOLID | Robert C. Martin collected the principles, and Michael Feathers made the name | `clean-code` |
| DRY | Andy Hunt and Dave Thomas, in *The Pragmatic Programmer* | `clean-code` |
| YAGNI | Extreme Programming | `clean-code` |
| KISS | Usually credited to Kelly Johnson, an aircraft engineer at Lockheed | `clean-code` |
| Separation of concerns | Edsger Dijkstra, in 1974 | `clean-code` |
| Testing pyramid, test-driven development | [Mike Cohn](https://www.martinfowler.com/bliki/TestPyramid.html) for the pyramid. TDD is usually credited to Kent Beck. | `testing-strategy` |
| RED method | [Tom Wilkie](https://grafana.com/blog/2018/08/02/the-red-method-how-to-instrument-your-services/) | `production-watch` |
| Four golden signals | Google's book on site reliability engineering | `production-watch` |
| SLI, SLO, SLA | Common practice in operations | `production-watch` |
| Defense in depth | An old military idea, common in security | `security-check` |
| Principle of least privilege | Jerome Saltzer and Michael Schroeder, in 1975 | `security-check` |
| DORA metrics | [The DORA research programme](https://dora.dev/guides/dora-metrics/) | `ci-pipeline` |
| Root cause analysis | Common practice in safety and engineering | `incident-response`, and 5 Whys in `problem-framing` |

### AI-assisted coding

Some of these are established methods, and others are habits that people who code with AI agree on.

| Framework or workflow | From | Here |
|---|---|---|
| Spec-driven development | Many people. GitHub's [Spec Kit](https://github.github.com/spec-kit/) is a well-known version with its own tools. | `ai-assisted-coding` |
| Context engineering | Explained well in Anthropic's [article for agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | `ai-assisted-coding`, `client-repo-setup` |
| Plan, implement, verify | Close to the order in the [Claude Code docs](https://code.claude.com/docs/en/best-practices) | `ai-assisted-coding`, `ship-a-feature` |
| Test-driven development, and red, green, refactor | Usually credited to Kent Beck | `testing-strategy` |
| Human-in-the-loop | Common practice | `ai-assisted-coding` for code, `ai-approach` for products |
| Small batches | Common practice, and part of DORA's research | `ai-assisted-coding` |
| Systematic debugging | Common practice, with many versions | `debugging` |
| Regression testing | Standard practice | `debugging`, `testing-strategy` |
| Separate implementation and review | Common practice | `ai-assisted-coding`, `review-changes`, the `independent-reviewer` agent |
| Definition of done | [The Scrum Guide](https://scrumguides.org/scrum-guide.html) | `ai-assisted-coding`, and the `CLAUDE.md` template |
| Git worktrees | A feature of git | `ship-a-feature` |
| Rubber duck debugging | A story in *The Pragmatic Programmer* by Andrew Hunt and David Thomas | `debugging`, `teach-me-the-code` |

### Client communication and ownership

| Framework | From | Here |
|---|---|---|
| STAR | [DDI](https://www.ddi.com/solutions/behavioral-interviewing/star-method), who date it to 1974 | `client-communication` |
| SCQA, the Pyramid Principle and MECE | Barbara Minto, from [her time at McKinsey](https://www.mckinsey.com/alumni/news-and-events/global-news/alumni-news/barbara-minto-mece-i-invented-it-so-i-get-to-say-how-to-pronounce-it) | `client-communication` |
| BLUF | [Writing rules in the US military](https://en.wikipedia.org/wiki/BLUF_(communication)) | `client-communication` |
| RACI | Common practice | `client-engagement` |
| DACI | Usually credited to Intuit. [Atlassian's page](https://www.atlassian.com/team-playbook/plays/daci) explains it well. | `client-engagement` |
| RAID log | Common practice in project management | `client-engagement` |
| OODA loop | [John Boyd](https://fs.blog/john-boyd-ooda-loop/), a US Air Force colonel | `client-engagement` |
| Pre-mortem | Gary Klein, in Harvard Business Review, September 2007 | `client-engagement` |
| Post-mortem | An old practice. The version without blame is explained in [Google's book on site reliability](https://sre.google/sre-book/postmortem-culture/). | `client-engagement`, and `incident-response` for production |
