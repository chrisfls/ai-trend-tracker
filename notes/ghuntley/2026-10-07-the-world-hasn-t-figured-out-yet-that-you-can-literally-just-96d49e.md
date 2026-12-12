---
title: "the world hasn’t figured out yet that you can literally just fix everything with a Nix overlay"
url: https://ghuntley.com/nix/
source: ghuntley
kind: post
published: 2026-10-07
words: 2223
tags: [sandbox, security, testing, harness]
signal: 4
read: full
---

Argues for Nix and NixOS as the base for agent work: one definition for dev, CI and sandbox, safe sudo, whole-OS tests, and overlays that patch any dependency or tool.

## Ideas

- **Define the toolchain once (devenv/Nix) and reuse it for laptop, CI and ephemeral agent sandboxes.** He reports clients drifting between three environments and says one expression also builds Docker images; he dismisses mise as too weak.
- **Let agents use sudo on NixOS, since rollback makes it nearly unbreakable.** He prompts agents to use sudo as part of loop engineering and relies on instant rollback; asserted safety, no incident data.
- **Put the whole operating system under test with `runNixOSTest`.** His example boots two QEMU VMs (HAProxy and a Python web server), asserts firewall rules, negative controls (an untrusted source IP, no new outbound connections) and proxying through subtests that the agent loops against before deploy.
- **Remove dangerous capability from the tool itself with an overlay, for example a Git build without force-push.** He has used a patched Git in agent sandboxes for years and tests in a NixOS VM that `git push --force` fails; the same overlay mechanism patches OpenSSL or the kernel across the dependency graph.
- ⚠️ **Fix third-party vulnerabilities with overlays instead of waiting for upstream PRs.** Presented as a few lines per fix; no measured case.

Sources: https://ghuntley.com/nix/
