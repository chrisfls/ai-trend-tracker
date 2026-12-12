---
title: "Vibing a Non-Trivial Ghostty Feature"
url: https://mitchellh.com/writing/non-trivial-vibing
source: mitchellh
kind: pinnacle post
published: 2025-10-11
words: 3415
tags: [workflow, planning, review, subagents, cost]
signal: 5
read: full
---

Mitchell Hashimoto walks through 16 agent sessions that shipped a macOS update-notification feature in Ghostty (about $16 in tokens, roughly 8 hours of his time), with tips on planning, cleanup passes and when to stop letting the agent try.

## Ideas

- **Plan first with a read-only, higher-cost oracle subagent, save the plan to `spec.md`, and reference it in later sessions.** Prompt: plan UI only, no code, "consult the oracle". Small chunks are easier to review; a vague feature should not go to the agent in one go.
- **Use the agent for inspiration, then throw away its code and redo it yourself.** He prototyped UI first; the output was directionally right but not polished, which gave him the idea he lacked.
- **Cap hail-mary bug fixes at a few attempts while you research in parallel, and back out anything you do not understand.** On the titlebar bug four increasingly specific prompts failed; he pivoted the design (overlay at bottom-right), which also covers the hidden-titlebar mode. "AI is no longer the solution; it is a liability" when stuck.
- **Do anti-slop cleanup sessions: move code to better places, add docs, restructure the view model by hand.** Rewriting the view model as a tagged union instead of a struct of optionals made later agent sessions work; a backend attempt before that was thrown away.
- **Write a scaffold of function names and TODO comments by hand, then ask the agent to fill in the blanks.** He calls it the most reliable pattern; also "I broke a bunch of things, run the build and fix errors" while away.
- **Ask for simulations and test scenarios, which can be low quality because they are not shipped.** An extracted simulation file with happy path, not-found and error scenarios found three UX improvements.
- **End each feature with "what else am I missing? don't write code, consult the oracle", then do all of it and sort commits later.** The review pass found real issues; manual final review before merge is emphasized.
- **Cost and time as measured: 16 sessions, $15.98, about 8 hours across 3 calendar days.** He judges it faster than doing it alone mainly for SwiftUI styling iteration.

Sources: https://mitchellh.com/writing/non-trivial-vibing
