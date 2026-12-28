---
title: "Why the Anthropic Ralph plugin sucks (use a bash loop instead)"
url: https://www.aihero.dev/why-the-anthropic-ralph-plugin-sucks
source: matt-pocock
kind: post
published: 2026-12-21
words: 767
tags: [context, harness, workflow]
signal: 3
read: full
---

The author argues that the official Ralph plugin loops inside one session through a stop hook, so context fills and quality drops, while a bash loop starts fresh each time.

## Ideas

- **⚠️ Loop by starting a new process each iteration, not with a stop hook in one session.** The PRD, progress file and Git history carry the state; the author estimates the plugin reaches 50% context by the third task.
- **⚠️ Keep a session under about 40% of its context.** The author calls the rest a "dumb zone" where models make more mistakes, and gives no measurement.
