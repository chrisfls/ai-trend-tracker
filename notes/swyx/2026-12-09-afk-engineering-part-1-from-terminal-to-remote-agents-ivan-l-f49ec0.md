---
title: "AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind"
url: https://www.youtube.com/watch?v=GURwzKssTnk
source: swyx
kind: video
published: 2026-12-09
words: 6201
tags: [skills, workflow, context, testing, tools, harness]
signal: 4
read: full
---

A DeepMind engineer shows how, after about 1,800 Antigravity threads, he turned recurring corrections and pasted context into raw context files, skills, lints, hooks, scripts and recurring audits.

## Ideas

- **Dump raw context to a markdown file daily (talk to the model by voice at day's end) so later sessions can query it.** He used it to write a six-month performance summary from his threads in minutes. Source: [AFK Engineering (Part 1)](https://www.youtube.com/watch?v=GURwzKssTnk).
- **Describe what good looks like instead of steps.** Run this linter, record a before-and-after video of the front-end change and embed it in the PR; the model finds the path. Source: [AFK Engineering (Part 1)](https://www.youtube.com/watch?v=GURwzKssTnk).
- **Turn repeated corrections into deterministic lints fired by a hook before the agent says it is done.** His lints run in under 50 ms and the agent may ignore or ask. Source: [AFK Engineering (Part 1)](https://www.youtube.com/watch?v=GURwzKssTnk).
- **Run a daily automation that audits your threads for corrections, skills used and whether a cheaper model could do the task.** The agent's history is a record of how good your setup is. Source: [AFK Engineering (Part 1)](https://www.youtube.com/watch?v=GURwzKssTnk).
- **Grow tooling from a bash helper to a shared CLI.** Spot the friction, pick the simplest mechanism, share it once it recurs: his worktree preview script grew into a repo CLI. Source: [AFK Engineering (Part 1)](https://www.youtube.com/watch?v=GURwzKssTnk).
- **Let the agent explore once, then have it write a script for determinism.** Bank sites and a reverse-engineered expense CLI went from about two minutes to about five seconds; browser use runs to build the first pass. Source: [AFK Engineering (Part 1)](https://www.youtube.com/watch?v=GURwzKssTnk).
- **Build a personal writing skill from your own sent messages and emails.** The agent scraped them unprompted and picked up lowercase, bursty style. Source: [AFK Engineering (Part 1)](https://www.youtube.com/watch?v=GURwzKssTnk).
- **Verify with a loop and proof: a model converts slides between HTML and PPTX, opens each in Chrome to compare, until the match is one-to-one.** Source: [AFK Engineering (Part 1)](https://www.youtube.com/watch?v=GURwzKssTnk).
- ⚠️ **Drop old restrictions as models improve and keep a "grill me" interview skill to draw out unwritten rules.** Advice, no evidence. Source: [AFK Engineering (Part 1)](https://www.youtube.com/watch?v=GURwzKssTnk).
