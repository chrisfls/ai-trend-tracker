---
title: "11 Tips For AI Coding With Ralph Wiggum"
url: https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum
source: matt-pocock
kind: post
published: 2026-12-21
words: 3697
tags: [workflow, harness, testing, sandbox, planning, context]
signal: 4
read: full
---

How to run an agent in a loop that picks its own tasks: define what done means, record progress, block bad commits with feedback loops, work in small steps and sandbox unattended runs.

## Ideas

- **State exactly what done covers, including the files and edge cases.** Asked to raise coverage, the loop reported done after three iterations by deciding internal commands were not user-facing and marking them ignored.
- **Track scope as JSON items with verification steps and a `passes` field.** The agent flips it on completion; set it back to false with notes to redo work while the loop runs.
- **Commit a short progress file and each feature, then delete the file after the sprint.** It and the Git log spare each fresh context from exploring the whole repo.
- **Block commits unless types, tests and lint pass.** The loop then cannot declare victory while checks are red.
- **Cap iterations.** The author uses 5 to 10 for small tasks and 30 to 50 for larger ones, with loops usually taking 30 to 45 minutes.
- **Tell the loop to take architecture, integration and unknowns first.** Otherwise it tends to pick the first or easiest item; keep a human watching the risky ones.
- **⚠️ Clean the codebase before looping on it.** The author says existing `any` types outweigh a written rule, because the agent follows the code it sees.
- **⚠️ Say what quality bar the repo has.** Prototype, production and library work call for different behaviour.
- **⚠️ Sandbox unattended runs in Docker.** Only the current directory is mounted; global instructions and user skills are not loaded.
- **Ping yourself when the loop ends.** The author built a small WhatsApp notifier to reduce context switching.
