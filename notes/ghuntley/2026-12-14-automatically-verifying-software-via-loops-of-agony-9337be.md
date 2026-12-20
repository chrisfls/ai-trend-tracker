---
title: "automatically verifying software via loops of agony"
url: https://ghuntley.com/agony/
source: ghuntley
kind: post
published: 2026-12-14
words: 1648
tags: [testing, evals, workflow, sandbox]
signal: 3
read: full
---

A recipe for verifying AI-written software with property-based testing plus an agent swarm that injects faults: first build a property catalogue, then author property tests, then run a chaos prompt that writes one report per fault. The author recently left Antithesis, whose open-source libraries and skill packs the recipe relies on, and gives no results from running it.

## Ideas

- **Generate a property catalogue with a skill, then write property tests from it.** The prompt uses the `antithesis-research` skill with as many agents as wanted to catalogue properties across the codebase, then authors property tests in Hegel (a Rust engine with bindings for other languages) or Bombadil (for web, mobile, desktop and terminal) using their skill packs. A domain expert should pick the high-value properties, for example "a customer is charged only once", because models are still weak at inferring what matters. [post](https://ghuntley.com/agony/)
- **Tell the agent to report problems, not fix them.** Both prompts say to write one markdown file per issue in `faults/<issue-name>.md` and to implement no fixes, so a human decides next steps. [post](https://ghuntley.com/agony/)
- **Run a chaos-testing swarm on Linux, and keep it contained.** The prompt asks agents to skew clocks, tear or drop disk IO, drop network connections with netem, and stress CPU and memory against the property tests. It allows sudo installs but restricts outbound network access and does all work on one machine. The author estimates $10k+ of tokens over a couple of loops. ⚠️ No findings or numbers are reported. [post](https://ghuntley.com/agony/)
- **Pair verification with falsification.** The author argues that failing to find a proof says nothing about whether a theorem is wrong, so random testing such as QuickChick supplies counterexamples, and he suggests property tests over formal methods for most teams. [post](https://ghuntley.com/agony/)
