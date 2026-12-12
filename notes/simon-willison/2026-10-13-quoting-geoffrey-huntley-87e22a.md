---
title: "Quoting Geoffrey Huntley"
url: https://simonwillison.net/2026/Oct/13/geoffrey-huntley/
source: simon-willison
kind: post
published: 2026-10-13
words: 89
tags: [harness, tools, prompting, workflow]
signal: 4
read: full
---

Quote: replace a drifting AGENTS.md instruction with a pre-commit hook that fails the commit and injects a corrective prompt.

## Ideas

- **Move a rule the agent ignores into a pre-commit hook that checks the diff, fails the commit, and injects a prompt telling the agent what to do.** Example: the hook finds direct calls to observability modules that bypass the diagnostics library and tells the agent to use it. Author reports compliance went to ten out of ten, whereas updating AGENTS.md left a delta that drifted. Source: https://simonwillison.net/2026/Oct/13/geoffrey-huntley/
