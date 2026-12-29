---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

our invoice extractor keeps getting stuff wrong and the client is annoyed. the outputs are in invoice_runs.jsonl and the prompt we use is extractor_prompt.txt. the rows from the weekly random pull are just random, the client_complaint ones are what they emailed us about. can you figure out what's going wrong, what we should fix first, and make evals so it doesn't come back? i can't run the extractor from here so just work from the files.

Input files: invoice_runs.jsonl, extractor_prompt.txt
