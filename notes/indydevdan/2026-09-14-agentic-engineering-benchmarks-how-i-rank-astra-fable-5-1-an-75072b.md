---
title: "Agentic Engineering Benchmarks: How I RANK Astra, Fable 5.1, and Open-Weights"
url: https://www.youtube.com/watch?v=9weiIHy9T_0
source: indydevdan
kind: video
published: 2026-09-14
words: 8552
tags: [evals, models, cost, workflow]
signal: 3
read: full
---

The author picks five benchmarks (Terminal-Bench, APEX Agents, AutomationBench, AA-Omniscience, DeepSWE) for choosing models for long-horizon, no-human agent work and ranks current models on them. Most of it is model-specific results; the selection method is the reusable part.

## Ideas

- **Choose a model on performance, cost and speed together, not score alone.** On Terminal-Bench the leading model and Fable 5.1 looked close on score, but the leader cost roughly 4x less per task and used about 2.5x fewer tokens. The author proposes "useful agent output per hour" as the target metric, which he says is hard to measure.
- **Build your own small index of 3 to 5 benchmarks that match your work, and drop saturated ones.** A flat line across models (long-context retrieval) carries no information; look for variance. Using the AA index alone hid that an open-weights model beat another one on agentic coding and that a cheap model dominated its price tier.
- **Keep a tiered model stack (state of the art, workhorse, lightweight) instead of one model.** Assign cheap workhorse models to long-horizon work where speed can be sacrificed (a Flash-class model ranked high on DeepSWE at 10x lower cost) and reserve frontier models for planning. "Combine compute, don't select compute."
- **Count guardrail violations as failures when comparing models.** AutomationBench fails a run that completes the task but trips a guardrail; the ranking changed sharply when violations were ignored (Claude models rose). Author says turn must-not-fail rules into code validation steps in the workflow.
- **Pick models for pipelines by their willingness to say "I don't know".** The hallucination benchmark gives no penalty for abstaining; one upstream hallucination corrupts every later agent. Give agents an explicit way to give up or declare done, and note that one lab's swarm incident reportedly followed from having none (⚠️ asserted).
