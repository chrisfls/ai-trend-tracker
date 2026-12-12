---
title: "Inference Engineering for Coding Agents — Philip Kiely, Baseten"
url: https://www.youtube.com/watch?v=u-Gy1PQ4dYw
source: swyx
kind: video
published: 2026-12-06
words: 4443
tags: [cost, models, context, subagents, evals]
signal: 4
read: full
---

An inference provider explains how to route coding-agent requests between a strong and a cheap model, handle prefix caching and subagent sessions, and make agent-driven kernel work actually speed up end-to-end serving.

## Ideas

- **Route between two models on predicted success minus task-level cost, not token price.** Trained on public SWE-style benchmark traces (each task run 4x on the strong model and 8x on the cheap one to cut label noise), using task embeddings plus a head reading the cheap model's internal activations. Result: 72% cheaper with under one point of quality loss and at most 429 ms added at p95. Source: [Inference Engineering for Coding Agents](https://www.youtube.com/watch?v=u-Gy1PQ4dYw).
- ⚠️ **Do not send an easy follow-up turn to the cheaper model when the expensive model holds the warm cache.** Multi-turn tasks make KV-aware routing matter; stated without numbers. Source: [Inference Engineering for Coding Agents](https://www.youtube.com/watch?v=u-Gy1PQ4dYw).
- **Send a session ID header, and give a subagent a new session only if you compact heavily.** Compaction pays off only when the subagent takes many steps on the compacted context; for short single-turn subagents, skip compaction and keep the parent's session ID to reuse the cached prefix. Source: [Inference Engineering for Coding Agents](https://www.youtube.com/watch?v=u-Gy1PQ4dYw).
- ⚠️ **Let the model write its own compaction summary instead of a deterministic harness process.** Relayed from his research lead: summarisation is part of the models' RL training. Source: [Inference Engineering for Coding Agents](https://www.youtube.com/watch?v=u-Gy1PQ4dYw).
- **Gate agent-written kernel changes on correctness and end-to-end performance checks, driven by whole-workload profiling, and record lessons in agent memory.** A faster isolated kernel often does not speed up the model; fusion, launch overlap and graph batching did, with agent-proposed changes on image-generation models. Source: [Inference Engineering for Coding Agents](https://www.youtube.com/watch?v=u-Gy1PQ4dYw).
