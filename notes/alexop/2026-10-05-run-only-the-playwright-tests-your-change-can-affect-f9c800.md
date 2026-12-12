---
title: "Run Only the Playwright Tests Your Change Can Affect"
url: https://alexop.dev/posts/run-only-affected-playwright-tests/
source: alexop
kind: post
published: 2026-10-05
words: 1185
tags: [testing, workflow, harness, cost]
signal: 4
read: full
---

Selects browser tests from the changed files: feature folders own tagged scenarios, a dependency map pulls in consumers, and anything shared or unknown runs the full suite.

## Ideas

- **Map changed files to owning features, add dependent features, and run only scenarios tagged with those features via Playwright `--grep`.** In a small Nuxt shop (`tools/impact.ts`, a `pnpm verify run --affected` CLI), four PRs executed 4, 5, 10 and 14 of 14 browser tests for checkout, search, cart and shared-CSS changes, and all passed. These are counts, not a speed benchmark.
- **Fall back to the full suite for shared styles, dependencies, test infrastructure, unknown files or an unavailable git comparison; run full on main, weekly and on demand.** Docs-only changes select no browser scenarios but still run static checks and unit tests.
- **Shadow the selector while evaluating it: set `SHADOW_FULL_SUITE=true` so selective passes continue into a full run to expose misses.** He notes a post-merge full run cannot protect the PR pre-merge.
- **Give each scenario a stable `@id:` and feature tags, and tag cross-cutting journeys with every feature they cover.** Ownership map accuracy is the dependency; a feature folder does not prove isolation.

Sources: https://alexop.dev/posts/run-only-affected-playwright-tests/
