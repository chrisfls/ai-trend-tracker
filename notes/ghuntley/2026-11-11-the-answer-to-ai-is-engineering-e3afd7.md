---
title: "the answer to ai is engineering"
url: https://ghuntley.com/answer/
source: ghuntley
kind: post
published: 2026-11-11
words: 3033
tags: [security, testing, harness, sandbox, review]
signal: 5
read: full
---

Conference talk write-up: optimise for incident response speed, with Nix as one source of truth, capability removal, a sandboxed root loop, and deterministic back pressure (hooks, architecture checks, property-based testing).

## Ideas

- **Remove a dangerous capability from the tool instead of prompting against it: patch Git so it cannot force push.** He asked Claude for a Nix overlay with no force push and applies it in agent sandboxes, laptops and production; anything with Git as a transitive dependency gets the patched version ("remove its ability to do it").
- **Define dev laptop, CI, agent sandbox and production Docker image from one Nix/devenv file.** He says this removes drift (onboarding in 48 hours, "works on my machine", sandbox drift) and that Nix's graph yields very optimised images.
- **Run loops with the agent as root inside a throwaway NixOS environment, and test the whole OS with NixOS tests.** The agent inspects databases and journals; a two-VLAN load-balancer test asserts network rules before an increment becomes a preview deployment. He warns never to use root on production hosts or give agents production databases; reproduce via a copied database with restricted outbound access.
- **Do not let the loop close on bad code: block git push with a pre-commit hook (or prek) when it does not compile, and add static checks on domain coupling.** Example: SQL domain must never reference API domain; he argues much code review can be engineered away this way. ⚠️ Asserted.
- **Add property-based testing and fuzz the UI against properties.** Properties such as "a refund happens once across the lifecycle" or "reversing twice returns the original"; Bombadil loads a JS/TS app in a browser, perturbs it and returns counterexamples; Hegel is a Rust core with per-language bindings. The speaker works at the vendor, so the pitch is promotional.
- **Reduce open-source dependencies: have the agent build small well-specified libs in a loop, or vendor sources into the repo.** About a year of his own practice; ⚠️ no measurements. Plus the AGENTS.md reminder trick for temporary patches (see patch the planet).

Sources: https://ghuntley.com/answer/, https://ghuntley.com/patch/
