---
title: "Ralph Wiggum as a \"software engineer\""
url: https://ghuntley.com/ralph/
source: ghuntley
kind: pinnacle post
published: 2025-07-14
words: 4784
tags: [harness, context, subagents, testing, planning, workflow]
signal: 5
read: full
---

Ralph is a bash loop that feeds one fixed prompt to a coding agent forever; the author builds a whole compiler this way and explains how he tunes the prompt, the plan file and the back pressure. Best for greenfield work, explicitly not for existing codebases.

## Ideas

- **Run the agent in a bare loop (`while :; do cat PROMPT.md | claude-code ; done`) with one item per loop.** Each loop gets a fresh context; the model picks the most important item from a plan file. He built a compiler and a language with no training data this way; a YC hackathon field report claims 6 repos shipped overnight. Only about 170k of context is usable, so keep each loop small.
- **Allocate the same stack every loop: `specs/*` (one spec per file, written after a long requirements conversation) plus `fix_plan.md`.** The plan is a prioritised bullet list; he deletes and regenerates it often with a dedicated planning-mode prompt ("study specs, use up to 500 subagents to compare src against specs, list TODOs and placeholders"), then switches back to build mode.
- **Keep the primary context as a scheduler and push expensive work to subagents, but cap validation at one subagent.** Fan out freely for search and file writes; a single subagent runs build/tests, because hundreds of parallel builds create bad back pressure.
- **Tune the prompt like a guitar: every observed failure becomes a "sign" line in the prompt.** Examples: "don't assume not implemented, search first with subagents" (ripgrep false negatives cause duplicate implementations), "DO NOT IMPLEMENT PLACEHOLDERS" (models chase compiling code), "resolve unrelated bugs or log them in fix_plan.md". He watches the stream to spot patterns; no universal prompt exists.
- **Wire fast back pressure into every loop: type checker, static analyser, and a unit-scoped test run after each change.** Speed of the wheel matters; he notes Rust is correct but slow for LLM retries, and says dynamic languages need dialyzer or pyrefly or output becomes a "bonfire".
- **Make the agent write why each test matters in the test's doc comment.** Later loops have no memory of the reasoning, and the notes help them decide whether to keep, change or delete a failing test.
- **Let the loop maintain its own AGENT.md with run/build commands, updated by a subagent, kept brief and free of status reports.** Learnings about commands that needed several tries are written back so later loops skip them.
- **Commit, push and tag on green inside the loop, and reset hard when the repo breaks.** On a broken tree he chooses between `git reset --hard` and a rescue prompt; once he pasted a huge error file into Gemini to get a plan for the loop.
- **Loop the output back to the model: add logging, or inspect generated artifacts such as LLVM IR.** Claimed as "incredibly important".
- ⚠️ **Prefer a monolithic single-process agent over multi-agent communication.** Argued by analogy to microservices with non-deterministic services; no comparison offered.

Sources: https://ghuntley.com/ralph/
