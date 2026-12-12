---
title: "You've Got Comments"
url: https://ampcode.com/news/github-listeners
source: thorsten-ball
kind: post
published: 2026-10-12
words: 294
tags: [workflow, harness, review, parallelism]
signal: 3
read: full
---

Release note: the agent subscribes to GitHub PR comments, reviews and CI via webhooks, and can spawn one orb per new issue or PR.

## Ideas

- **Let the agent that opened a PR subscribe to its comments, reviews and CI for the latest commit, so failures and questions land in the same thread with context.** Built on a central GitHub webhook handler that forwards events to one orb or spawns a new one per event. Source: [You've Got Comments](https://ampcode.com/news/github-listeners)
- **Start a fresh sandbox per new issue or PR (optionally filtered by label) with a summary waiting, and route later comments to the same thread.** Subscriptions can be edited or paused in settings. Source: [You've Got Comments](https://ampcode.com/news/github-listeners)
