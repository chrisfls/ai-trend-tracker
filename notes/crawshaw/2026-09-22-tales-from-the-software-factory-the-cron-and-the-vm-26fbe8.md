---
title: "Tales from the Software Factory: The Cron and the VM"
url: https://blog.exe.dev/cron-vs-vm
source: crawshaw
kind: post
published: 2026-09-22
words: 338
tags: [workflow, tools, sandbox]
signal: 3
read: full
---

Short post: replace a CI cron that nags you with a bot VM that does the task up to the finish line and hands you a diff.

## Ideas

- **Make maintenance bots produce the proposed change plus a button to queue it, not an alert telling you to do it.** The author threw away a CI-cron check that posted to Slack when the LLM gateway's model list was out of sync, and ran a cheap VM bot instead that outputs a diff and a "queue in CI" button; bots are checked in and continuously deployed from the monorepo. ⚠️ One example, no numbers. Source: [Tales from the Software Factory: The Cron and the VM](https://blog.exe.dev/cron-vs-vm)
