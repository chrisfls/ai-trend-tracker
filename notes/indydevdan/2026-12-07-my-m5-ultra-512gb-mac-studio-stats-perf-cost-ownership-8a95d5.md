---
title: "My M5 Ultra 512GB Mac Studio STATS: Perf, Cost, OWNERSHIP"
url: https://www.youtube.com/watch?v=NiFJ-ooQJIo
source: indydevdan
kind: video
published: 2026-12-07
words: 8460
tags: [models, cost, security, harness, workflow]
signal: 2
read: full
---

Hardware video: benchmarks and token-cost payback math for a $26k local inference machine, with an ownership argument for running private work on local models.

## Ideas

- ⚠️ **Move private or proprietary work to locally run models and keep traces on your own machines (agent session files plus a local inference server).** Author asserts zero-data-retention is a promise, not ownership; he still uses frontier models for the hardest work and reports open models about 2x behind. Source: https://www.youtube.com/watch?v=NiFJ-ooQJIo
- **Use tiny local decision/classifier models for routing questions.** Author reports 100 calls in 4.1 seconds and ~74ms per call on a 'which team owns this ticket' prompt. Source: https://www.youtube.com/watch?v=NiFJ-ooQJIo
- **Run a 'near loop' fleet agent that operates benchmarks and scales agents across devices for you.** Author's setup; reports 10 parallel local agents at 250K context each (2.5M tokens in flight). Payback math: 28 years with one agent, 4.3 years with ten around the clock. Source: https://www.youtube.com/watch?v=NiFJ-ooQJIo
