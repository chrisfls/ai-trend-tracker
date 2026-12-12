---
title: "Have an Agent Babysit Your Migrations"
url: https://blog.exe.dev/autopilot-migrations
source: crawshaw
kind: post
published: 2026-12-01
words: 546
tags: [workflow, planning, skills, harness]
signal: 5
read: full
---

Describes a skill that makes the agent that wrote a change drive a multi-stage migration to completion, with all planning front-loaded while a human is attentive.

## Ideas

- **Front-load a whole migration into one session: write the entire branch of commits (including later ones not yet safe to roll out), plan every step, the signals to watch and when a human must confirm.** Example sequence: dual writes, backfill, feature-flag reads, ramp, remove flag, stop dual writes, remove data. A week-long rollout can be "shipped" in one session. Source: [Have an Agent Babysit Your Migrations](https://blog.exe.dev/autopilot-migrations)
- **Let the same agent that wrote the code complete the rollout, using persistent long-lived VMs and a plain skills file.** The agent supplies "executive function": remembering, deciding and nudging each step across days, which previously left migrations unfinished with shortcuts taken. Source: [Have an Agent Babysit Your Migrations](https://blog.exe.dev/autopilot-migrations)
- **Have a deployment-supervisor agent watch every deploy and escalate problems, which makes continuous delivery safe.** Source: [Have an Agent Babysit Your Migrations](https://blog.exe.dev/autopilot-migrations)
- **Make the skill do risky work only in normal working hours, early in the day and week, no holidays, so humans are awake if it fails.** ⚠️ Policy, no incident data reported. Source: [Have an Agent Babysit Your Migrations](https://blog.exe.dev/autopilot-migrations)
