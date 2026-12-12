---
title: "Shared Runners"
url: https://ampcode.com/news/shared-runners
source: thorsten-ball
kind: post
published: 2026-09-24
words: 214
tags: [security, sandbox, harness]
signal: 2
read: full
---

Release note: a runner can be shared with a workspace, with a warning about the trust it implies.

## Ideas

- **Share an agent runner only with people you would trust with a shell, give it a machine of its own, and prefer one machine per thread.** Shared runners run code as the owner with their files and credentials and threads can touch the same directories at once; with `--amp-env` a shared runner gets workspace and project secrets but never personal ones. ⚠️ Guidance, no measured result. Source: [Shared Runners](https://ampcode.com/news/shared-runners)
