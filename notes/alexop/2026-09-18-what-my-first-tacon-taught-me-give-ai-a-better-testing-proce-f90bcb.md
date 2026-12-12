---
title: "What my first Tacon taught me: give AI a better testing process and know your audience"
url: https://alexop.dev/posts/my-first-time-at-tacon/
source: alexop
kind: post
published: 2026-09-18
words: 2227
tags: [testing, evals, review, workflow]
signal: 3
read: full
---

Conference diary from a testing conference. Relevant bits: a requirements-to-tests pipeline that applies classic test-design techniques before generating code, and the author's reasoning about when generated tests need human review.

## Ideas

- **Generate tests in stages: have the model find unclear or missing requirements first, derive cases with boundary-value, equivalence-class and pairwise techniques, and only then write executable tests.** From a keynote by other speakers; the author's takeaway is to build constraints and validation around the model rather than a smarter model. No numbers reported.
- **Before dropping human review of generated tests, check the pipeline catches tests that pass while checking the wrong thing: reload after save, and break the save on purpose to see the test fail.** ⚠️ Explicitly a proposal; the author says he has not shown a measured case and notes an old save overwriting a newer edit could still slip through.
- **Give teams a shared Playwright helper library (for example a `doLogin` helper and page objects) so tests stay readable.** Reported from a colleague's company talk; no measured effect.

Sources: https://alexop.dev/posts/my-first-time-at-tacon/
