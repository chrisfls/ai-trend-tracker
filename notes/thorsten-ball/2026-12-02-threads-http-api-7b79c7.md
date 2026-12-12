---
title: "Threads HTTP API"
url: https://ampcode.com/news/thread-creation-api
source: thorsten-ball
kind: post
published: 2026-12-02
words: 273
tags: [workflow, tools, harness]
signal: 3
read: full
---

Release note: an HTTP API to create agent threads, read replies and post follow-ups, so alerts, CI and bots can delegate work.

## Ideas

- **Let automation start agent threads over an HTTP API and read the result: error-tracker alert makes a thread, CI failure on main makes a thread that opens a fix PR, a morning job sends the day's top errors for triage.** Three calls (`POST /threads`, `GET /threads/:id/messages`, `POST .../messages`) with scoped tokens; use a service account for team-level automation. ⚠️ Feature description, no results. Source: [Threads HTTP API](https://ampcode.com/news/thread-creation-api)
