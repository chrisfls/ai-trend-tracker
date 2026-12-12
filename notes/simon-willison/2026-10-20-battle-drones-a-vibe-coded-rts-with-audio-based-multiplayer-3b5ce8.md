---
title: "Battle Drones - a vibe coded RTS with audio-based multiplayer"
url: https://simonwillison.net/2026/Oct/20/battledrones/
source: simon-willison
kind: post
published: 2026-10-20
words: 3620
tags: [workflow, parallelism, testing, evals, prompting]
signal: 3
read: full
---

Author vibe-coded an RTS game in 12 iterations and 321 agent commits; the write-up lists prompts and what worked.

## Ideas

- **Ask the agent to playtest in bulk and rebalance from the results.** One 'make it a LOT more fun' prompt in a dynamic-workflow mode ran overnight with 1,000+ simulated playtests; reported 1,200 AI-vs-AI matches cut undecided games from 14% to 0.9%. Source: https://simonwillison.net/2026/Oct/20/battledrones/
- **Have the agent research and critique a design before building, and only build after you agree changes.** Used in the longest prompt for a new map mechanic. Source: https://simonwillison.net/2026/Oct/20/battledrones/
- **Build a deterministic simulation engine so replay and multiplayer stay in sync; swap Math.sin/cos for custom versions.** Chrome and Safari returned slightly different values and desynchronised replays. Source: https://simonwillison.net/2026/Oct/20/battledrones/
- **Let the agent build its own debug tools (model viewer, radio probe, agent-vs-agent replay viewer).** Author: 'tools are effectively free'. Source: https://simonwillison.net/2026/Oct/20/battledrones/
- **Let models play each other through a tool API with fog-of-war-limited state, with record/replay.** Agent battles (different LLMs fighting) were built from a one-paragraph prompt plus a proposal doc. Source: https://simonwillison.net/2026/Oct/20/battledrones/
