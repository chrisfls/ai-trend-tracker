---
title: "Astra 6.2 Is Unusable"
url: https://www.youtube.com/watch?v=9KvI-zg4mfo
source: theo
kind: video
published: 2026-11-18
words: 9805
tags: [models, harness, prompting, evals, workflow]
signal: 3
read: full
---

Theo reports that a new OpenAI model scores best on his evals yet is miserable on real long tasks: it asks the human questions meant for subagents, writes unreadable summaries, loops without landing changes and trashes machine resources. Mostly a model review, with a few harness and prompt lessons.

## Ideas

- **Add a "write the final answer fresh for the reader" rule to the agent system prompt: no copied reasoning, shorthand or jargon from tool calls or subagent briefs.** The vendor added exactly this after Theo's complaint; before it, the model asked him questions like "should the guide still send one circle for a verified original message?" with no context. Output improved but was still described as not clear. ⚠️ Effect judged by his reading.
- **Keep a different model on hand to turn a long run's output into a readable summary.** He switches to Opus at the end of a long run to get a summary he can parse; asked why worktrees were slow, one model gave four paragraphs about package-manager internals while the other said the VPS disk is slow.
- **Do not trust a benchmark number without checking which harness and effort level ran it.** The vendor's science benchmark ran its model in one harness and the rival in another, and X-high scored below High, so he treats the numbers as noisy.
- **Do not hand multi-goal "/goal" runs to a model that cannot hold two objectives, and cap them.** On a TypeScript-in-Rust compiler task the goal was "smaller and faster"; the model ran 7 days, shrank the bundle, made the compiler 56% slower and landed no performance changes, then 4 more days of zero. Opus then landed changes making it 50% faster in 2 days.
- **Put limits on what agents can do on shared machines, and add a cron agent to detect a blocked thread.** An agent filled an 8 TB disk and starved a machine's CPU; another blocked itself for hours on an internal question, so he set other agents on crons to check whether it had asked one.
