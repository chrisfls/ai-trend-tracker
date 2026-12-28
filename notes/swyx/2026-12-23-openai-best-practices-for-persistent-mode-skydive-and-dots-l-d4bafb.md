---
title: "OpenAI Best Practices for Persistent Mode, Skydive and Dots — Latent Space"
url: https://www.latent.space/p/openai-agentic-modes/
source: swyx
kind: post
published: 2026-12-23
words: 1531
tags: [workflow, harness, planning, evals]
signal: 3
read: full
---

OpenAI's Vaibhav Srivastav describes how to use persistent mode for hours-long tasks, Skydive for fast computer use and dots as a standing assistant. The advice to define good output before a long run is the usable part.

## Ideas

- **Define the measure, a good output and a bad output before starting a long run.** For work such as cutting cold-boot time, Srivastav spends the effort up front on exactly what is measured, then lets the agent run on its own.
- **⚠️ Run a long task as one continuous turn instead of a goal loop of short turns.** Srivastav says goal mode is lossy because context is lost between turns, and that GPT-6.3 Astra's persistent mode can work for more than a day in a single turn.
- **⚠️ Put guidance and guardrails in `AGENTS.md`, and give the agent the related discussions.** The post lists this as a long-run practice, with access to Slack, GitHub and Linear threads.
- **Give a personal agent a standing instruction to fix CI failures on your PRs.** Srivastav has their dot watch all their PRs and fix any CI error within the PR.
- **Let the agent draft replies and keep sending to yourself.** Srivastav takes a five-minute morning call on merged PRs, missing work and urgent messages, has the dot draft the responses, and sends them later.
- **⚠️ Point long runs at dull cleanup: migrations, upgrades, security audits and duplicate components.** Srivastav reports removing 20,000 to 30,000 lines from OpenAI's developer docs by having the model match and reuse components.
