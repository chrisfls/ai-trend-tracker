---
title: "patch the planet"
url: https://ghuntley.com/patch/
source: ghuntley
kind: post
published: 2026-10-20
words: 543
tags: [security, workflow, harness, memory]
signal: 4
read: full
---

A live incident write-up: after a certificate authority was compromised, the author asked an agent whether his NixOS fleet was affected, applied a fleet-wide patch through a single source of truth, and left a dated reminder in AGENTS.md so the agent would later back the patch out.

## Ideas

- **Leave a dated reminder section in AGENTS.md that tells the next agent to check a condition and remove a temporary workaround.** The example gives the date, the exact check (is the nixpkgs commit in the channel?), the files to delete, the verification and "delete this section". He used it instead of a ticket; result: temporary patch he expects to be removed without human work. Reported as a plan, not yet observed in the post.
- **Ask the agent "is my fleet affected by X?" against a single source of truth, then have it patch, commit and autodeploy.** With Nix, one overlay fixes transitive dependencies for the whole fleet; one prompt went from detection to plan to fix.

Sources: https://ghuntley.com/patch/
