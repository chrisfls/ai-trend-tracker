---
title: "Anthropic Rebuilt Git (yes really)"
url: https://www.youtube.com/watch?v=hiI0Vk4NgeY
source: theo
kind: video
published: 2026-11-11
words: 9812
tags: [workflow, review, testing, harness, parallelism]
signal: 4
read: full
---

Theo reads Anthropic's post on replacing Git with an in-house server-centric source control system for 30,000 merges a day, and draws lessons on rethinking human-scale tooling for agents. Much is Git internals; the agent-practice lessons are in the second half.

## Ideas

- **Shift the safety bet from gating merges to fast detection and undo.** Anthropic dropped the global merge-queue lock for post-merge and pre-deploy automated testing, with Claude resolving concurrent-change conflicts; Theo reports landing 50+ PRs in about 4 hours between 6-hourly nightlies, relying on being able to revoke a bad build, and suggests a merge queue where Claude lands approved changes in groups (⚠️ idea only).
- **Put a hard API boundary between agent clients and the system so they cannot invent slow workarounds.** Anthropic exposes every source-control query as an API, so tools and CI jobs need no local clone; Theo notes clients given internals invent crazy slow solutions. Reported effect: about 99% cache hits per tier, infrastructure 200x smaller, checkouts 14-84x faster for agent environments.
- **Review a change's intent, not every line, and keep humans for saying no.** The 7-person team reviews every change request for intent; they found agents violating constraints (for example brute-force reading the commit log to find when a change merged) and adversarial review pushing over-engineering from hypothetical concerns, so engineers steer Claude away from it.
- **Assign an agent to each component as a monitor, in its own Slack channel.** Anthropic's "super fans" watch telemetry and logs for one component (daemon, cache, merge queue) and catch subtle issues that threshold alerts miss, alongside traditional alerts.
- **Give agents a rewrite pass on prototypes, and back the result with simulation and fuzzing.** Anthropic had Claude rewrite a handwritten ingestion pipeline with no further instructions: 20x less memory, 4x faster, invariants kept; they also built hermetic simulations of every non-trivial infrastructure interaction plus fuzzing and rate limiting.
- ⚠️ **Rebuild or replace tools whose switching cost has collapsed.** Theo cites his own clone of a vendor's analytics data to ClickHouse on object storage (over 10x cheaper) and the Git checkout waiting he measured: about 1,000 CI hours, 42 days, on his project.
