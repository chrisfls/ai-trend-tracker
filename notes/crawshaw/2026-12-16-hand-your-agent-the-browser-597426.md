---
title: "Hand Your Agent the Browser"
url: https://blog.exe.dev/sharing-with-agents
source: crawshaw
kind: post
published: 2026-12-16
words: 357
tags: [tools, sandbox, security, workflow]
signal: 2
read: full
---

Agents struggle with login screens, so the author logs in himself and hands the agent remote control of his browser, over a Unix socket locally or an encrypted tunnel from a VM. It is a short description of his own tools, with no results.

## Ideas

- **Invert login: sign in yourself, then give the agent remote control of that browser session.** He built this into Shoulder and Eyebrows, his own tools. It works over Unix sockets on one machine, or over Tailcat, an encrypted point-to-point tunnel protected by a long random string and able to cross NATs, when the agent is on a VM. The motivation is that Google Cloud and Slack app setup need a browser and menu copy-pasting. ⚠️ He says it "works great" with no measurements, and does not discuss the exposure of a logged-in session. [post](https://blog.exe.dev/sharing-with-agents)
- **Let two agents hand off through a shared channel.** He has agents coordinate through mayfly.chat instead of copying a handoff document by hand, and says Magic Wormhole or Tailcat would also work. ⚠️ Anecdote only. [post](https://blog.exe.dev/sharing-with-agents)
