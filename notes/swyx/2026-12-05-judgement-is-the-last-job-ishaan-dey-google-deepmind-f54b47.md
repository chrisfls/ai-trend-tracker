---
title: "Judgement Is the Last Job — Ishaan Dey, Google DeepMind"
url: https://www.youtube.com/watch?v=JNcLmpm7Gds
source: swyx
kind: video
published: 2026-12-05
words: 2378
tags: [harness, ux, workflow, models]
signal: 3
read: full
---

A product lead on Google Antigravity argues that as models improve you should revisit old design decisions, leave an extension surface for users, and slow down to apply judgment about what is worth building.

## Ideas

- **Re-test harness assumptions each model generation.** Example: Antigravity's turn-based message queue (feed the model small steps one at a time) became obsolete once models could take user intent immediately and decide themselves whether to spawn workers. Source: [Judgement Is the Last Job](https://www.youtube.com/watch?v=JNcLmpm7Gds).
- **Ship an extension (plugin) surface and mine it for core features.** Agent swarms began as a plugin in Antigravity's extensibility system, then moved into the product; users build personal dashboards and team tools on it; about 100,000 internal users feed back. Source: [Judgement Is the Last Job](https://www.youtube.com/watch?v=JNcLmpm7Gds).
- **Simplify the agent-manager UI to the latest semantic step instead of a wall of tool calls.** Described as the outcome of iterating on what "better" means; no usage numbers. Source: [Judgement Is the Last Job](https://www.youtube.com/watch?v=JNcLmpm7Gds).
- ⚠️ **After an agent finishes something instantly, pause to decide whether it should exist.** Closing advice, no evidence. Source: [Judgement Is the Last Job](https://www.youtube.com/watch?v=JNcLmpm7Gds).
