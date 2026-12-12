---
title: "How To Give Claude Unlimited Usage"
url: https://www.youtube.com/watch?v=NBCM_ZoWZo8
source: theo
kind: video
published: 2026-11-11
words: 8001
tags: [evals, sandbox, parallelism, workflow, testing, cost]
signal: 5
read: full
---

Theo explains how he keeps agents running for days on huge projects: give them a programmatic pass/fail target, then keep removing whatever blocks them, especially compute.

## Ideas

- **Frame long tasks as hill-climbs against a verifiable target, with the stop condition stated as a number.** For a Rust port of the TypeScript compiler he pinned the reference compiler, had the agent match its outputs on real projects (plus injected random errors), then added "do not stop until 2x faster"; the first working build was slower, and the loop kept going. Reported scale: about 7,884 commits, 1,800 revisions, roughly $38k of API-equivalent usage versus a few hundred dollars on subscriptions.
- **When the target is not testable by code, have an agent panel judge screenshots against reference footage.** For a from-scratch skateboarding game, the goal required the agent to capture screenshots of its build, compare them with real game footage via a panel of LLM judges after each build it liked, and iterate; the thread ran 4 days, about 12 billion tokens and 25 human prompts (mostly "continue"). Theo says it was only passable, and it wasted about $800 chasing the skybox.
- **Give agents on-demand disposable VMs with snapshots instead of shared build slots.** With a VM CLI he had the agent build the repo once, snapshot it, and spin up copies per task; gate time fell from 70 minutes to about 6 minutes, landing about 2-3x more changes a day. Before that, agents waited up to 12 hours per run for a free machine; moving builds to hosted CI runners cut it to 1.2 hours.
- **Periodically ask a second thread what is blocking the long-running one, and fix that.** Answers found an out-of-memory crash (the agent built a run queue), then a compute shortage (more machines, then cloud runners), then slow Rust builds, which led him to write a faster compiler for a Rust subset (17-minute builds in 12 seconds, output within 20% of Cargo's speed). He frames this as a repeating loop: define the check, equip the agent, ask what slows it.
- **Choose tedious, mechanical tasks that need no taste for unattended runs.** Large ports and rewrites suit agents since they do not tire of tedium (his claim, ⚠️), and RL training on verifiable rewards is why they work when the check is code-based (⚠️ his explanation of why).
