---
title: "Self-Hosted Orbs"
url: https://ampcode.com/news/self-hosted-orbs
source: thorsten-ball
kind: post
published: 2026-10-22
words: 1596
tags: [sandbox, harness, tools]
signal: 3
read: full
---

Explains Amp's self-hosted orbs: you run `amp orb provider ./dispatch`, and a script you write maps spawn, pause and delete requests onto your own infrastructure.

## Ideas

- **Define the sandbox backend as a tiny contract: one dispatch program that reads `ORB_OPERATION` (spawn, pause, delete) and `ORB_ID` from the environment and starts `amp orb bootstrap` in the machine.** Examples are given for Docker, E2B, Apple containers, Modal, Vercel, Daytona, exe.dev and a Helm chart for Kubernetes; backends without pause (Modal) snapshot the filesystem and resume from it. Requirements: fast start, fast resume, long retention, scale to zero. Source: [Self-Hosted Orbs](https://ampcode.com/news/self-hosted-orbs)
- **Self-host the agent sandbox only when you must, such as for regulated code location, internal networks or custom hardware.** The vendor says it supports only its end of the contract, not every infrastructure. Source: [Self-Hosted Orbs](https://ampcode.com/news/self-hosted-orbs)
