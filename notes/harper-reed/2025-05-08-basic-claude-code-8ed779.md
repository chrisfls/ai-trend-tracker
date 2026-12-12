---
title: "Basic Claude Code"
url: https://harper.blog/2025/05/08/basic-claude-code/
source: harper-reed
kind: pinnacle post
published: 2025-05-08
words: 1514
tags: [planning, testing, harness, workflow, prompting]
signal: 4
read: full
---

Describes a spec, prompt-plan and loop workflow with Claude Code, made safe with TDD, linting and pre-commit hooks.

## Ideas

- **Generate `spec.md` and `prompt_plan.md` with a reasoning model, then drive the coding agent with a loop prompt: find incomplete prompts, verify, implement, make tests pass, commit, mark the item completed, pause for review.** Plans are 8-12 steps; greenfield builds take 30-45 minutes (a basic C interpreter worked in an hour); the progress state lives in the plan file. Source: [Basic Claude Code](https://harper.blog/2025/05/08/basic-claude-code/)
- **Make agents write the test and a mock first, then replace the mock with the real thing.** The author calls TDD "the most effective counter to hallucination and LLM scope drift"; his team now runs far higher test coverage than before. ⚠️ Self-reported, no metrics. Source: [Basic Claude Code](https://harper.blog/2025/05/08/basic-claude-code/)
- **Put linters, formatters and type checks in pre-commit hooks, since the agent always wants to commit and gets corrected before CI.** Uses the `pre-commit` package with a config file; keeps failing agent runs out of CI. Source: [Basic Claude Code](https://harper.blog/2025/05/08/basic-claude-code/)
- **Use `CLAUDE.md` for TDD rules and style, and custom slash commands with arguments for repeated prompts (e.g. `/user:gh-issue #45`), plus per-project command sets.** Notes the agent misuses `uv` unless told. Source: [Basic Claude Code](https://harper.blog/2025/05/08/basic-claude-code/)
