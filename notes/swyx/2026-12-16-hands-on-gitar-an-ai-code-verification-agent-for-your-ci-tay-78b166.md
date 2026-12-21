---
title: "Hands-on Gitar: An AI Code Verification Agent for Your CI — Taylor Luttrell-Williams, Sonar"
url: https://www.youtube.com/watch?v=d9EXwn1Eshs
source: swyx
kind: video
published: 2026-12-16
words: 6760
tags: [review, testing, context, workflow, harness]
signal: 3
read: full
---

A Sonar workshop on Gitar, a vendor AI PR reviewer and CI-failure fixer, across three PRs in a ticketing app. The product pitch is skipped; the reusable part is how business intent is fed to a reviewer as files and rules.

## Ideas

- **Put business rules in a review-context directory the reviewer reads.** `.gitar/review/all-in-pricing.md` states "every price shown is all-in; checkout must never charge more than listed". On the $3.50-per-ticket fee PR the reviewer flagged hidden-fee violations that a code-only review lacks. ([source](https://www.youtube.com/watch?v=d9EXwn1Eshs))
- **Add rules that fire on a condition and force a structured PR comment.** A rule says that when a PR changes how prices are calculated or returned, post a "Price display check" table (endpoint, field, what the customer pays, all-in yes/no/n/a), so a human reviewer sees the check without reading code. ([source](https://www.youtube.com/watch?v=d9EXwn1Eshs))
- **Review for intent as well as defects.** The out-of-the-box review on the ticket-transfer PR found that cancelling a transferred ticket also cancelled the recipient's, so a seller could cancel for a refund after transferring. It was an intent bug, not a test failure. ([source](https://www.youtube.com/watch?v=d9EXwn1Eshs))
- **Fix on a comment and chain auto-apply and auto-merge behind required checks.** `gitar fix` starts an iterative fix that must keep tests passing; `gitar auto apply` and `gitar auto merge on` let it push and merge when CI is green, which needs GitHub auto-merge enabled and a ruleset requiring the test status check. On the QR-scan PR a refactor dropped a `checked_in_at` guard and the agent diagnosed the failing test. ([source](https://www.youtube.com/watch?v=d9EXwn1Eshs))
- **Pair the probabilistic reviewer with deterministic static analysis.** The presenter, from Sonar, says the two are complementary. ⚠️ Asserted by the vendor. ([source](https://www.youtube.com/watch?v=d9EXwn1Eshs))
