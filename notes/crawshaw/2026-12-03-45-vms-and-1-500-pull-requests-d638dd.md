---
title: "45 VMs and 1,500 Pull Requests"
url: https://blog.exe.dev/45-vms-and-1-500-pull-requests
source: crawshaw
kind: post
published: 2026-12-03
words: 491
tags: [parallelism, subagents, workflow, models, cost, security]
signal: 4
read: full
---

Customer story of a software factory of role-specific agent VMs that closed 1,500 pull requests in a week while rebuilding an architecture.

## Ideas

- **Build a factory of single-role agents (implementer, reviewer, merger, backlog curator) on separate VMs fed by a dispatcher that hands each a GitHub ticket, spinning VMs up for work and down after.** Result: 1,500 PRs closed in the first week with 45 VMs; the new architecture, specced in GitHub issues by one person alone, reached parity with the team's build in two days. Source: [45 VMs and 1,500 Pull Requests](https://blog.exe.dev/45-vms-and-1-500-pull-requests)
- **Spread work across several model providers and use different models per task to control cost.** The factory spent "five figures" on tokens. ⚠️ A customer testimonial, no breakdown. Source: [45 VMs and 1,500 Pull Requests](https://blog.exe.dev/45-vms-and-1-500-pull-requests)
- **Give the team a chat-based way to steer the factory: a Slack and GitHub agent that listens, curates tickets and manages it, so most people never touch the infrastructure.** Integrations connect VMs to GitHub without handing agents the keys. Source: [45 VMs and 1,500 Pull Requests](https://blog.exe.dev/45-vms-and-1-500-pull-requests)
