---
title: "steipete/agent-scripts: 5 commits to skills/, AGENTS.MD"
url: https://github.com/steipete/agent-scripts/compare/e060719f310c...ee5f52261134
source: steipete
kind: repo changes
published: 2026-12-12
words: 8204
tags: [skills, harness, workflow, security, parallelism]
signal: 3
read: full
---

Most of this diff updates the `codex-first` and `codex-huge-context` skills so Codex workers default to GPT-6.3 Astra instead of GPT-6.2 Sol, which is model churn. The non-churn changes move fallback rules into a script, log stderr, and tighten a security audit. The diff was cut at 60,000 of 95,158 characters, in the tests.

## Ideas

- **Capture a worker's stderr to a log and not to `/dev/null`.** In `codex-first` the launch recipes changed from `2>/dev/null` to `2>"$LOG"`, and the rule "Suppress stderr" became "Capture stderr in a per-worker log so a failed launch retains its session ID and error classification". The skill says a fresh launch that dies on capacity still prints its `session id`, so resume that session and don't relaunch.
- **Enforce a prose rule in the resume script.** "Ultrafast only on request, and only on `gpt-6.2-sol`" is now checked by `validate_tier` in `scripts/codex-resume`, which dies for other models, before the run and on each attempt. The script's tests gained cases for 401, missing-bearer and both-models-limited backoff.
- **Make a route failure keep the model and drop only the provider flag.** `codex-first` and `codex-resume` used to fall back to a different model (GPT-6.1 Sol) when the direct-API route failed. They now keep the primary model (6.3 Astra) on the saved provider, and `CODEX_ROUTE_FALLBACK_MODEL` overrides it. Capacity limits switch between Astra and Sol, with backoff of 180, 360, 540 and 720 seconds when both are limited.
- **Fail a preflight on unsafe settings and warn on stale ones.** `codex-huge-context`'s `preflight.rb` now warns on missing catalogue entries, standard profiles and older same-family model pins, so unattended hosts keep running during a migration. Unsafe provider or context settings remain errors. The skill adds a "Rebuild for a new Codex release" procedure: back up configs, start from `codex debug models --bundled`, match by slug, carry over local overrides.
- **Treat a failed ACL check as unsafe.** `fleet-maintenance` gained a rule that token parents must belong to the current user and reject group and other writes, and that "ACL inspection failures are unsafe, never a clean audit". The new `op-path-acl.py` has 195 lines of tests.
