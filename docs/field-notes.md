# What companies learned running this in production

I went through [primaprashant/llms-in-production](https://github.com/primaprashant/llms-in-production), a reading list of engineering write-ups about LLMs in real products, and compared 14 of them with these skills. Claude read the articles and I kept what changed something here. Everything below is in our words. The figures are the companies' own.

## What changed in this repo

| What they found | Where | What we did about it |
|---|---|---|
| A generated query can name tables or columns that don't exist, and Uber says it hasn't fully solved that. In QueryGPT, the person sees the chosen tables and can change them. | [Uber, QueryGPT](https://www.uber.com/en-JP/blog/query-gpt/) | New skill, `data-question-assistant` |
| Uber's finance agent checks a person's permissions before it runs a query. It tests generated SQL by comparing results, because there are many right ways to write one. | [Uber, Finch](https://www.uber.com/en-JP/blog/unlocking-financial-insights-with-finch/) | `sql_eval.py` compares rows and catches forbidden tables |
| For repeated questions, Grab lets the model choose from saved queries and functions, and doesn't have it write new ones. | [Grab, reports](https://engineering.grab.com/transforming-the-analytics-landscape-with-RAG-powered-LLM) | "Saved queries" comes before generated SQL in the skill |
| The same evaluation gives different results when nothing changed. The QueryGPT team doesn't act on swings of about 5%. | [Uber, QueryGPT](https://www.uber.com/en-JP/blog/query-gpt/) | `run_evals.py --before` says when a gain could be luck |
| Invoice accuracy is tracked for each field, with exact matching for invoice numbers and looser matching for descriptions. An earlier model did well on the header and badly on line items. | [Uber, invoices](https://www.uber.com/en-IN/blog/advancing-invoice-document-processing-using-genai/) | `score_fields.py`, with a match type for each field |
| Uber plans to process an invoice with no person only where past accuracy is 100%. | [Uber, invoices](https://www.uber.com/en-IN/blog/advancing-invoice-document-processing-using-genai/) | `--by` shows each supplier's record, and how wrong it could still be |
| Asked for "NO", a model also returned "No" and other forms, and the variety grew with volume. | [Mercari](https://engineering.mercari.com/en/blog/entry/20231219-leveraging-llms-in-production-looking-back-going-forward/) | Unexpected answers are counted in `document-extraction` |
| Enough control characters in the input, such as backspaces, could make a 2023 model ignore part of its instructions. | [Dropbox, security](https://dropbox.tech/machine-learning/prompt-injection-with-control-characters-openai-chatgpt-llm) | `cleanText` removes characters people can't see |
| Storing embeddings between steps, so one document isn't processed again for each question, was part of a redesign that cut the cost of a summary by 93%. Dropbox reports speed for the slower requests as well. | [Dropbox, previews](https://dropbox.tech/machine-learning/bringing-ai-powered-answers-and-summaries-to-file-previews-on-the-web) | `llm_cost.py` shows waiting time, and stored steps are in `pii-and-cost-check` |
| Ordinary PDF readers broke the tables in policy documents, so the answers had no chance. | [Uber, policy assistant](https://www.uber.com/en-JP/blog/enhanced-agentic-rag/) | `rag-architecture` starts by reading the extracted text |

## What they confirmed

- Give the model a way to say "none". Grab's data tagging does. ([Grab, classification](https://engineering.grab.com/llm-powered-data-classification))
- Use a yes or no judge that explains itself, and compare it with people first. ([LinkedIn](https://www.linkedin.com/blog/engineering/ai/automated-genai-driven-search-quality-evaluation))
- Check a plan or a query with code before running it. ([Dropbox Dash](https://dropbox.tech/machine-learning/building-dash-rag-multi-step-ai-agents-business-users))
- Split a hard task into steps and check the result of each. ([Shopify](https://shopify.engineering/evolution-product-classification))
- Test prompts like code, and keep versions. ([Chip Huyen](https://huyenchip.com/2023/04/11/llm-engineering.html))
- Compare a small fine-tuned model with an off-the-shelf one on the same test before choosing. ([Mercari, fine-tuning](https://engineering.mercari.com/en/blog/entry/20240913-fine-tuning-an-llm-to-extract-dynamically-specified-attributes/))

## What the articles leave out

Most report a gain and say little about failures after launch, who fixes them, or how they checked their LLM judge. Several give relative figures with no starting point. They're written by the teams that built the systems, so read them as good evidence of what a problem looks like, and weaker evidence of how well it was solved.

## Not read

Eight more would have been useful and couldn't be opened by the tool: four from DoorDash (support automation, chatbot knowledge, menu photos and menu descriptions), and one each from Zillow, Airbnb, Nextdoor and Swiggy. Nothing here comes from them. DoorDash's support automation and Zillow's fair housing write-up look like the two to read first.
