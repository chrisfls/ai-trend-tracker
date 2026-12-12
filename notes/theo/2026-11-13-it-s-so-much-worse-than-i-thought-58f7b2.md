---
title: "It’s so much worse than I thought…"
url: https://www.youtube.com/watch?v=5BrgFY5jIn4
source: theo
kind: video
published: 2026-11-13
words: 4184
tags: [models, evals, cost, harness]
signal: 2
read: full
---

Theo follows up on Gemini 4 Carbon: measured on his own agent threads it is about five times slower than other models, mostly from 11-plus seconds of wait before each step starts, which compounds across multi-step turns. Much of the video is a rant at Google staff.

## Ideas

- **Measure latency on real multi-step agent turns, not single-request benchmarks.** Benchmark time covers one request; his own thread logs showed 5x slower for like-for-like work, with each step waiting over 11 seconds for first output, so a model that takes more steps compounds it.
- **Watch for the harness changing your measurement.** After three of nine judge runs he updated a skill telling agents to stop a slow reviewer and get back to work; the numbers after that understate the slowness. Lesson: tell agents what to do about slow tools, and note when you do.
- **Count cache reads in agent cost tests.** He reports about a 30% chance that a prompt written to cache is not read back from it on one provider. ⚠️ Asserted; the data is not shown here.

