---
title: "ELITE Agentic Engineers Are LEAVING THE LOOP... Here’s why"
url: https://www.youtube.com/watch?v=52JX83rGPLc
source: indydevdan
kind: video
published: 2026-10-26
words: 5800
tags: [workflow, sandbox, harness, hype, career]
signal: 2
read: full
---

An opinion piece arguing engineers should move from in-the-loop prompting to near-the-loop (prompt, click, cron) and then out-of-the-loop agents, recapping earlier durable-agent demos and promoting an upcoming course. One new demo, a screenshot-matching loop, adds a concrete pattern.

## Ideas

- **Start agents from events, not from yourself.** Webhooks, cron, log streams, tickets, UI drops and classifier hits trigger the workflow; the human is only a reviewer who clicks to approve between detect, triage, patch, apply and verify. ⚠️ The claim that 80% of work can run this way is asserted.
- **Run a build, screenshot, compare loop against a similarity score until it passes a threshold.** A UI replicator given a mock design loops in a cloud sandbox with two or more agents; Astra reached an 86.1% match on one interface and a copy-matching task stopped improving after the third pass. About 30 minutes unattended.
- **Reduce the tool surface for product agents.** The author suggests adding damage control or removing bash entirely so the agent has exactly the actions it needs.
- **Judge yourself by how many agents are doing useful work without you.** ⚠️ Asserted KPI with no measurement.
