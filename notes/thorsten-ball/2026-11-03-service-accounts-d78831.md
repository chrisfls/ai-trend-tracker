---
title: "Service Accounts"
url: https://ampcode.com/news/service-accounts
source: thorsten-ball
kind: post
published: 2026-11-03
words: 455
tags: [security, workflow, harness]
signal: 3
read: full
---

Release note: workspace-owned service accounts with their own API keys, so team automations and CI-triggered agent threads outlive any one person.

## Ideas

- **Run team-owned automations (PR review listeners, recurring docs checks) under a shared service identity with its own keys, not a person's account.** Prompt shape: "set up a listener so any new PR triggers a new orb that reviews it; the orbs should be owned by the whole team"; threads are viewable and steerable by all members, so give it only credentials you would give everyone. Source: [Service Accounts](https://ampcode.com/news/service-accounts)
- **Trigger the agent from CI on failure with a service-account key: `if tests_failed; then AMP_API_KEY=... amp -ox "Tests failed. Is this a real regression or a flaky test?"`.** Source: [Service Accounts](https://ampcode.com/news/service-accounts)
