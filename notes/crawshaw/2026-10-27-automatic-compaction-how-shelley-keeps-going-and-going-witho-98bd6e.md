---
title: "Automatic Compaction: How Shelley Keeps Going and Going Without Losing the Plot"
url: https://blog.exe.dev/compaction
source: crawshaw
kind: post
published: 2026-10-27
words: 715
tags: [context, harness, tools, cost, memory]
signal: 5
read: full
---

Explains Shelley's third compaction design: a harness nudge at about 200k tokens and a model-driven tool that trims tool outputs and squishes history segments, with a linter and an append-only log.

## Ideas

- **Nudge the model at about 200k tokens to compact, and give it a tool to truncate specific tool outputs and "squish" ranges of history into rewritten segments with pointers to originals.** The model sees an indexed message list, suggests what to collapse, and the harness replays the log with chunks replaced; the compaction is invisible to the model afterwards. Source: [Automatic Compaction: How Shelley Keeps Going](https://blog.exe.dev/compaction)
- **Lint the compaction proposal (too big or too small) and let the model retry; it is usually right on the second try.** The author tuned linter heuristics by having the agent backtest its own past conversations. Source: [Automatic Compaction: How Shelley Keeps Going](https://blog.exe.dev/compaction)
- **Keep an append-only message log in SQLite with compaction as special messages, and give the agent a skill that hints at the query to read what was compacted away.** Third implementation; earlier ones restarted a "generation" with a summary, then preserved recent messages. Source: [Automatic Compaction: How Shelley Keeps Going](https://blog.exe.dev/compaction)
- **Expect long runs to be affordable: one long Opus 5.5 conversation cost about $25 over 4 compactions with context capped near 200k; cache misses show as $1 spikes after idle time.** Auto compaction on by default let him stop managing context by hand. Source: [Automatic Compaction: How Shelley Keeps Going](https://blog.exe.dev/compaction)
