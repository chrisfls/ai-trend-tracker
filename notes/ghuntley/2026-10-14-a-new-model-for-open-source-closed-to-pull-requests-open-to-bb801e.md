---
title: "a new model for open source: closed to pull requests, open to remix."
url: https://ghuntley.com/remix/
source: ghuntley
kind: post
published: 2026-10-14
words: 685
tags: [workflow, harness, security]
signal: 3
read: full
---

Proposes that maintainers close pull requests and let consumers remix software with small overlays defined once and reused across dev shells, images, NixOS tests, CI and agent sandboxes.

## Ideas

- **Capture a local patch as a Nix overlay instead of a fork or upstream PR, and reuse it everywhere.** Example: an overlay that makes Git refuse force-push appears consistently in dev shells, container images and system tests. He will disable PRs on his own repos, keep discussions open, and publish remix guidance.
- ⚠️ **Treat ideas as the valuable unit, not generated patches, and have agents summarise network-graph remixes for maintainers.** Proposed model; no results yet.

Sources: https://ghuntley.com/remix/
