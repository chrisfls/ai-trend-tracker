---
title: "Locating the source of a mysterious beep with Claude"
url: https://simonwillison.net/2026/Nov/9/mysterious-beeps/
source: simon-willison
kind: post
published: 2026-11-09
words: 1777
tags: [workflow, harness, tools, sandbox]
signal: 3
read: full
---

Author had a coding agent build a multi-device acoustic locator that found a beeping carbon monoxide detector to within 40cm.

## Ideas

- **Start by having the agent write a problem.md describing the problem and constraints, and let it research prior art.** The agent found the 2007 BeepBeep paper and built from it. Source: https://simonwillison.net/2026/Nov/9/mysterious-beeps/
- **Give the agent live perception and a hot-swap channel: a WebSocket that pushes new code to listeners.** The agent could change listeners without anyone touching each device to re-grant microphone permission; author calls it giving the agent ears. Source: https://simonwillison.net/2026/Nov/9/mysterious-beeps/
- **Add a calibration mode (clap test) and a 'this is the target' marker so the agent can verify its detections.** Reported accuracy about 40cm in a real room. Source: https://simonwillison.net/2026/Nov/9/mysterious-beeps/
