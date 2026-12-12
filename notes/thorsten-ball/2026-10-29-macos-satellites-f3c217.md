---
title: "macOS Satellites"
url: https://ampcode.com/news/macos-satellites
source: thorsten-ball
kind: post
published: 2026-10-29
words: 492
tags: [sandbox, tools, cost, harness]
signal: 3
read: full
---

Describes splitting an agent thread across a Linux sandbox and an on-demand ephemeral Mac, after a whole-thread-on-Mac design proved too slow and costly.

## Ideas

- **Keep the agent thread on a fast Linux sandbox and attach a short-lived Mac only for build, run and test work that needs macOS.** The Mac boots in about 30 seconds with Xcode and simulators, code syncs from the orb, screenshots and logs return to the thread; edits stay on the orb. The earlier design, whole threads on a Mac, failed because Docker and backends took minutes to start and per-thread Mac disks were costly. Source: [macOS Satellites](https://ampcode.com/news/macos-satellites)
- **Keep an ephemeral machine warm for about 20 minutes after use to reuse its build cache for follow-ups, then delete it.** The agent decides when it needs the Mac; archiving the thread deletes it at once; priced at $2/hour (6 CPUs) or $4/hour (12 CPUs). Source: [macOS Satellites](https://ampcode.com/news/macos-satellites)
