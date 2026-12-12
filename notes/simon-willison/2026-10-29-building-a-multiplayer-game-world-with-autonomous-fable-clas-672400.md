---
title: "Building a multiplayer game world with autonomous Fable-class models"
url: https://simonwillison.net/2026/Oct/29/how-i-built-the-most-ai-pilled-company-in-the-world/
source: simon-willison
kind: post
published: 2026-10-29
words: 525
tags: [workflow, harness, security, cost, models]
signal: 3
read: full
---

Summary of a company shipping to production hourly with autonomous agents, with the author's scepticism about higher-stakes use.

## Ideas

- ⚠️ **Treat an hour without a ship as a SEV-0 and let incident-owning agents handle alerts and rollback in 30 seconds.** Reported by the company (about 60% of work starts from a production error or bug report; spend about 30x payroll in tokens); author found it surprising and doubts it fits higher-stakes software. Source: https://simonwillison.net/2026/Oct/29/how-i-built-the-most-ai-pilled-company-in-the-world/
- **Break things on purpose to test recovery paths when agents own incidents.** Same source. Source: https://simonwillison.net/2026/Oct/29/how-i-built-the-most-ai-pilled-company-in-the-world/
- **Check that an agent's security fix does not just disable the feature.** The company says one model made features secure by turning them all off. Source: https://simonwillison.net/2026/Oct/29/how-i-built-the-most-ai-pilled-company-in-the-world/
