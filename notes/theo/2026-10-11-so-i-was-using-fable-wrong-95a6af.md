---
title: "So I was using Fable wrong..."
url: https://www.youtube.com/watch?v=-XWSJM-Ue-o
source: theo
kind: video
published: 2026-10-11
words: 9101
tags: [prompting, harness, context, review, workflow, skills]
signal: 4
read: full
---

Goes through the vendor prompting guide for a new Claude model and adds the author's own habits: define the end state, let the model run long, and stop configuring around problems that no longer exist.

## Ideas

- **End every prompt with an explicit end state and an out: "merge when green and you are happy", "file the PR and tell me", or "if not happy, tell me, otherwise continue".** Examples include a risky runtime merge where the model answered "not ready", proposed a staging shadow mode, then ran 1h34m and 42m unattended and merged. Sources: https://www.youtube.com/watch?v=-XWSJM-Ue-o
- **Give a PR babysit skill with scope limits: act only on checks newer than the last push, verify each bot finding against source, no scope creep, no filler comments, rebase when main moves, stop and report if another PR makes it obsolete.** The last two lines were added after agents scope-crept and posted filler. Sources: https://www.youtube.com/watch?v=-XWSJM-Ue-o
- **Add a rule for stopping points rather than behavior rules: do not end the turn before the work is done; report unrelated bugs as follow-ups instead of fixing them.** The vendor guide reports unrequested additions and committed test code dropping substantially with no change in task success after the second instruction. Sources: https://www.youtube.com/watch?v=-XWSJM-Ue-o
- **Delete behavioral and formatting rules from the context file and re-add only those the model still violates; check that a fallback AGENTS.md is not now being read by Claude.** He has none; notes the latest Claude Code reads AGENTS.md when no CLAUDE.md exists. Sources: https://www.youtube.com/watch?v=-XWSJM-Ue-o
- **Ask for progress updates only if you want them; this model writes fewer by default.** It can be steered by asking for one line before work and a standalone closing recap. Sources: https://www.youtube.com/watch?v=-XWSJM-Ue-o
- **Name what to keep in compaction summaries in the context file.** Vendor guide says the model that compacts will follow it. Sources: https://www.youtube.com/watch?v=-XWSJM-Ue-o
- **Have the main model call a second vendor's model for review and for computer-use verification, then fix and retest before reporting.** Author finds the second model a slightly better reviewer and better at macOS computer use, while the first writes better code. Sources: https://www.youtube.com/watch?v=-XWSJM-Ue-o
- ⚠️ **Reset to defaults: stop managing context windows, drop the context monitor, use the permission modes that auto-approve, and rebuild config from empty.** Author only changes full-screen and proxy routing. He argues larger context costs little because cache reads got cheaper; asserted, not measured. Sources: https://www.youtube.com/watch?v=-XWSJM-Ue-o
