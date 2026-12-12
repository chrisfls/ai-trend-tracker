---
title: "My LLM codegen workflow atm"
url: https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/
source: harper-reed
kind: pinnacle post
published: 2025-02-16
words: 3094
tags: [planning, prompting, workflow, context, testing]
signal: 4
read: full
---

Describes a spec, then plan, then execute workflow: a one-question-at-a-time brainstorm yields a spec, a reasoning model turns it into a test-driven prompt plan and checklist, and a coding tool executes it step by step.

## Ideas

- **Hone the idea with a model that asks one question at a time, then have it compile a developer-ready `spec.md`.** The prompt: "Ask me one question at a time so we can develop a thorough, step-by-step spec... only one question at a time", ending with a request for requirements, architecture, data handling, error handling and a testing plan. Source: [My LLM codegen workflow atm](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/)
- **Feed the spec to a reasoning model to produce a series of small, test-first prompts that each build on the last and end by wiring things together (no orphaned code), saved as `prompt_plan.md`, plus a `todo.md` checklist the coding tool ticks off to keep state across sessions.** The model iterates on step size until steps are "small enough to be implemented safely with strong testing, but big enough to move the project forward"; the planning takes about 15 minutes. Source: [My LLM codegen workflow atm](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/)
- **Set up the boilerplate and tooling yourself before executing the plan so the model does not default to its favourite stack.** He notes Claude tends to output React unless the language and style foundation exists. Source: [My LLM codegen workflow atm](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/)
- **For legacy code, pack the repo into one file with a bundler tool and run prompt templates over it (code review, GitHub issues, missing tests, README) via a shell task runner.** Tasks like `LLM:generate_missing_tests` run `cat output.txt | LLM -t template > file.md`, can be overridden per repo, and the generated "issues" are pasted one at a time into the coding tool on a new branch. Source: [My LLM codegen workflow atm](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/)
- **Use the plan file as the guard against going "over your skis"; when stuck, pass the whole codebase back to the model to debug.** Keep tests and a doc to check against; take a break when lost. ⚠️ Experience, no numbers. Source: [My LLM codegen workflow atm](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/)
- **Fill model wait time with brainstorming another project.** He notes the workflow is solo: bots collide, merges are bad, and team use is unsolved. ⚠️ Observation. Source: [My LLM codegen workflow atm](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/)
