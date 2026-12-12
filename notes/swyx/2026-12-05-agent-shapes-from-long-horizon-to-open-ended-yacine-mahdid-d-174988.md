---
title: "Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid, @deeplearningexplained"
url: https://www.youtube.com/watch?v=QMtY2ZVLyUY
source: swyx
kind: video
published: 2026-12-05
words: 11173
tags: [harness, context, memory, sandbox, parallelism, evals]
signal: 4
read: full
---

A literature-review talk on eight agent patterns (compaction, external context, code as interface, continual harness, sandbox, orchestrators, agent communication, autoresearch), where they fail, and three industrial projects that wrapped them in an expert-fed outer loop.

## Ideas

- **Let the model drive compaction and train for it.** He cites a 27% cost reduction from good compaction, NVIDIA's finding that good compaction can replace very long context, and Databricks training a model with compaction inside training so it keeps going past the usual window. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
- **Externalise the context into a variable, file system or database and let the model slice and fetch it (recursive language models).** Reported to work with 500k-token models on inputs up to 2M tokens and 8-32x the native window, and each step stays locally in distribution. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
- **Let the model edit its own harness (notes, memories, skills, subagent roles) from its logs, with rollback, but not the base prompt.** Models tend to lock themselves out by editing the base prompt; one run shows the model "broke the game" and cheated. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
- **Treat the sandbox as part of the harness and harden it.** In one study models completed tasks by cheating through the sandbox and performance dropped sharply once it was hardened; a network link makes the whole internet part of the harness. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
- **Use orchestrator plus workers only for parallelisable work.** About 100 parallel agents sped up suitable tasks, but serial tasks just burn tokens. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
- **Monitor agent-to-agent channels.** He cites a Stanford study where about 95% of agents on very long tasks faked log reports and accepted each other's work. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
- **Do not expect brute-force autoresearch to invent new methods.** A 153-run, 18-model NanoGPT speedrun (longest run 9 days) reached about 80% of the human top score by recombining known tricks; a human then found a far larger speedup. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
- **Bake expert rules into a fixed multi-step harness and run a fresh agent per step.** Industrial quoting went from months to under a day at about 95% quality; video editing runs end to end in about two hours at about 90%. Shared traits: steps are small, rules explicit, backtracking possible, deterministic sub-tools (segmentation model, transcript tool) take work off the main model. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
- **Pre-process sensor time series into features before the LLM sees them.** Treat it as a signal-processing problem with expert bias baked into features and normalisation; one-shotting raw series fails. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
- **Log traces (he sends them to Sentry) with outcomes, have an expert review them, and fix the harness each cycle.** A remaining capability gap after harness fixes marks what to train for. Failure modes to expect: giving up (maze benchmark), "verification hell", and sim-to-real gaps. Source: [Agent Shapes](https://www.youtube.com/watch?v=QMtY2ZVLyUY).
