---
title: "Artifacts"
url: https://ampcode.com/news/artifacts
source: thorsten-ball
kind: post
published: 2026-11-02
words: 268
tags: [workflow, ux, planning, parallelism]
signal: 3
read: full
---

Release note: agents write per-thread shared documents (artifacts) for plans and reports, and re-read human edits before changing them.

## Ideas

- **Have the agent write long output (plan, report, call notes) as an editable document beside the thread, and tell it to read the human's edits first and merge them instead of overwriting.** Examples: an agent analysed 60 threads on wasted model calls while waiting on shell commands and wrote findings plus a two-step plan; users tick checklists, fix tables, rewrite paragraphs. Source: [Artifacts](https://ampcode.com/news/artifacts)
- **Build competing implementations in parallel sandboxes and have the agent compare them side by side in one document with cost and ship order.** Example: two Markdown-preview versions built in two orbs, then summarized together. Source: [Artifacts](https://ampcode.com/news/artifacts)
