---
title: "How Shelley Handles Asynchronous Tool Calls"
url: https://blog.exe.dev/async-tools
source: crawshaw
kind: post
published: 2026-12-21
words: 682
tags: [harness, subagents, tools, parallelism]
signal: 4
read: full
---

The Shelley coding agent moves slow tool calls and all subagents to the background and wakes the model when they finish, which works with current models and lets the user keep talking while work runs.

## Ideas

- **Background a tool call that runs past an interval.** After 60 seconds Shelley returns the log path, PID and kill command, and later sends the tail of the output as a message; the author reports frontier models handle this without trouble, including setting timers with `sleep 300 && echo timer done`.
- **Deliver user messages while tools are still running.** Because work is in the background, the model sees a new message without waiting for every call to finish or the user pressing stop.
- **Send a reminder when a background task has been outstanding for a while.** A task may never finish, so Shelley nudges the model to stop the agent from never coming back.
- **Background subagents immediately and give them `message_parent(..., end_of_turn)`.** Few subagent tasks are fast, and the tool separates "turn ended but work is still running" from "there is something to tell the parent".
- **Count an agent as working while background tasks, model output or foreground calls are outstanding.** Backgrounding complicates the data model, so define the busy state over all three.
- **⚠️ Reuse one long-lived conversation for a recurring ops task or multi-day migration.** With async tools and compaction, the author finds instructions get briefer and the agent more accurate over iterations.
