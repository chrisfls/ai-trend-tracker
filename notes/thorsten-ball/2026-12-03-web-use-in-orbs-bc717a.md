---
title: "Web Use in Orbs"
url: https://ampcode.com/news/web-use-in-orbs
source: thorsten-ball
kind: post
published: 2026-12-03
words: 297
tags: [sandbox, security, tools]
signal: 3
read: full
---

Release note arguing for browser tasks in cloud sandboxes over computer use on the user's own machine, with the infrastructure that makes it workable.

## Ideas

- **Run web tasks in a remote sandbox with only the logins that task needs, not in a local browser with everything you are signed in to.** The authors prefer it because no windows open while you work and the agent cannot touch other accounts; found no blockers so far. ⚠️ Preference, no measurements. Source: [Web Use in Orbs](https://ampcode.com/news/web-use-in-orbs)
- **Make remote browsing viable: route the sandbox through a residential or office connection when sites block cloud IPs, and keep reusable browser profiles (cookies, sign-ins) across sandboxes.** Also passkey sign-in via the sandbox. Source: [Web Use in Orbs](https://ampcode.com/news/web-use-in-orbs)
