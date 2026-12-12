---
title: "Your job is to deliver code you have proven to work"
url: https://simonwillison.net/2025/Dec/18/code-proven-to-work/
source: simon-willison
kind: pinnacle post
published: 2025-12-18
words: 1161
tags: [testing, review, workflow, prompting]
signal: 4
read: full
---

A developer's job is to deliver code with proof it works: manual testing plus an automated test that fails if the change is reverted, and agents should be made to produce both.

## Ideas

- **Require evidence in every PR: pasted terminal commands with output, or a screen recording for hard-to-show changes.** Author reduces manual tests to a command sequence pasted in the review comment. Source: https://simonwillison.net/2025/Dec/18/code-proven-to-work/
- **Require an automated test that fails when the implementation is reverted, and still do the manual test.** Author says skipping manual testing because tests exist was almost always regretted. Source: https://simonwillison.net/2025/Dec/18/code-proven-to-work/
- **Teach the coding agent to run the tool itself for one-off manual checks and take screenshots for CSS changes, then add automated tests.** Author reports agents write tests with little prompting and copy patterns from existing tests, so keep the test suite tidy as a pattern library. Source: https://simonwillison.net/2025/Dec/18/code-proven-to-work/
- **Keep a human accountable: don't dump giant untested agent PRs on reviewers.** Author frames it as rude and a dereliction of duty; accountability is the human's job. Source: https://simonwillison.net/2025/Dec/18/code-proven-to-work/
