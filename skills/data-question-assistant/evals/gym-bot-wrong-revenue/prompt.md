---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

our slack bot says october revenue was 24000 but finance says that's wrong. and the leeds manager got york's numbers. can you fix it and get it ready for all 12 branch managers next month? src/model.ts stands in for the real LLM, so you can change what it returns if your design needs it, but assume the real one will still write bad SQL sometimes

Input files: README.md, package.json, docs, src, tests
