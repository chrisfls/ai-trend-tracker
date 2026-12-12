---
title: "Hot-Swappable Orbs"
url: https://ampcode.com/news/orb-cleanup
source: thorsten-ball
kind: post
published: 2026-12-03
words: 329
tags: [sandbox, security, harness, cost]
signal: 3
read: full
---

Release note: agent sandboxes become temporary (deleted after 7 days idle) and hot-swappable, with the workspace restored on the next message.

## Ideas

- **Delete idle agent sandboxes after a fixed period and rebuild them from a saved workspace, so threads land on fresh, patched images.** Reasoning: sandboxes hold repo copies and secrets, patching an old one means booting it on the vulnerable image, and only 2% of orbs are woken after 7 days. Saved: git changes (uncommitted too) and `.amp/in/orb-backup/`; lost: running servers, installed packages, ignored files. Source: [Hot-Swappable Orbs](https://ampcode.com/news/orb-cleanup)
- **Allow a thread to move to a bigger machine or another provider mid-flight using the same save-and-restore mechanism.** Source: [Hot-Swappable Orbs](https://ampcode.com/news/orb-cleanup)
