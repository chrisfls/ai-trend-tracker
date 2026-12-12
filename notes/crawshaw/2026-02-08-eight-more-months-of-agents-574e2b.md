---
title: "Eight more months of agents"
url: https://crawshaw.io/blog/eight-more-months-of-agents
source: crawshaw
kind: pinnacle post
published: 2026-02-08
words: 1569
tags: [models, sandbox, harness, tools, workflow]
signal: 4
read: full
---

Opinionated update after a year of agents: the model matters most, built-in sandboxes fail, use a fresh VM, and design software to be easy for an agent to drive.

## Ideas

- **Use the best frontier model; cheaper or local models teach you the wrong limits.** The author says penny-saving models make you "learn the wrong lessons" because agent limits keep moving; his share of code written by the model rose from about a quarter (Feb 2025) to nine tenths (Feb 2026). ⚠️ Qualitative; ignores public benchmarks as gamed. Source: [Eight more months of agents](https://crawshaw.io/blog/eight-more-months-of-agents)
- **Skip the harness's built-in sandbox and give the agent a fresh VM with an unconstrained agent.** He found endless "may I run `cat foo.txt`?" prompts and sandbox-blocked builds unusable and "tried just about everything"; his product (exe.dev) starts a VM where a one-liner becomes a program. Source: [Eight more months of agents](https://crawshaw.io/blog/eight-more-months-of-agents)
- **Hand agents the raw API and let them build the tool, instead of the vendor's UI with a built-in helper.** Example: he had the agent pull all account data via the Stripe API into a local SQLite database and query that, from three sentences, which beat the vendor's SQL-query product with its own LLM. Source: [Eight more months of agents](https://crawshaw.io/blog/eight-more-months-of-agents)
- **Build tools for agents as you would for programmers: API first, plain interfaces.** Every customer has an agent writing code against your product. ⚠️ Stated as philosophy. Source: [Eight more months of agents](https://crawshaw.io/blog/eight-more-months-of-agents)
- **Expect reading time to dominate: his split went from 80-20 reading to writing (big company) or 50-50 (startup) to 95-5; he dropped the IDE for neovim with go-to-def only.** ⚠️ Self-report. Source: [Eight more months of agents](https://crawshaw.io/blog/eight-more-months-of-agents)
