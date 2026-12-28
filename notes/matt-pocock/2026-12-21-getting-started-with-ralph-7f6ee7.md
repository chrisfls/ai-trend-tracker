---
title: "Getting Started With Ralph"
url: https://www.aihero.dev/getting-started-with-ralph
source: matt-pocock
kind: post
published: 2026-12-21
words: 1034
tags: [workflow, harness, sandbox, planning]
signal: 3
read: full
---

A guide to the Ralph loop: run the same prompt repeatedly in a sandbox while the agent picks the next task from a PRD, records progress and commits.

## Ideas

- **Run a capped bash loop over a PRD and a progress file.** Each `claude -p` iteration does one task, runs tests and type checks, appends to `progress.txt` and commits, and the loop exits on `<promise>COMPLETE</promise>`.
- **Run single iterations by hand before going unattended.** A `ralph-once.sh` with `--permission-mode acceptEdits` lets you watch the behaviour and check each commit.
- **Run the unattended loop in a Docker sandbox.** `docker sandbox run claude` mounts the working directory and keeps commands away from the rest of the machine.
- **⚠️ Use the same loop for upkeep.** The author lists test coverage, lint, duplication (`jscpd`) and code-smell loops.
