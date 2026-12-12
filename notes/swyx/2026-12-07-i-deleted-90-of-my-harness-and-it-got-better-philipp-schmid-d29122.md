---
title: "I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind"
url: https://www.youtube.com/watch?v=AnUH-wLTizU
source: swyx
kind: video
published: 2026-12-07
words: 2967
tags: [harness, tools, cost, evals, mcp-vs-cli, prompting]
signal: 5
read: full
---

A DeepMind engineer rebuilds a coding agent around a single Bash tool and shows across about 350 tasks that accuracy stays flat while tokens and cost per task fall, advocating retesting the harness at every new model.

## Ideas

- **Replace dedicated file read, edit, plan and memory tools with one Bash tool.** The model chains more commands per call as it improves (2.2-3.7 per call for the newer model versus 1.3-1.8 for the older one), so one inline Python script makes all edits in 2 turns instead of about 10, and uses about 10x fewer tokens in his example and up to 3x fewer overall. Source: [I deleted 90% of my harness](https://www.youtube.com/watch?v=AnUH-wLTizU).
- **Measure tokens and cost per task, not only accuracy.** On about 350 coding, knowledge-work and terminal tasks with four harnesses, scores were roughly identical (single run each, so noisy), but the Bash-based harness was almost 2x cheaper with a higher cache hit rate. Source: [I deleted 90% of my harness](https://www.youtube.com/watch?v=AnUH-wLTizU).
- **Make Bash do the job of other tools.** Long-running commands return a file handle after a timeout so logs can be read later; planning and memory live in files; a CLI agent calls itself instead of needing subagent tools. One exception he added: a view-media tool, since `cat` on an image fills context with binary. Source: [I deleted 90% of my harness](https://www.youtube.com/watch?v=AnUH-wLTizU).
- **Cut system-prompt rules the model has absorbed.** He plots 2025 coding-agent prompts (many 100-token blocks of do and don't rules) against shrinking prompts now. Source: [I deleted 90% of my harness](https://www.youtube.com/watch?v=AnUH-wLTizU).
- **Rebuild a minimal harness from scratch about every six months and retest your tools and instructions with each model.** Models are trained post-hoc with a verifier and no one prescribes the tools, so a more complex harness gets worked around at extra cost. Source: [I deleted 90% of my harness](https://www.youtube.com/watch?v=AnUH-wLTizU).
- ⚠️ **Expect code mode (the model writes TypeScript or Python against MCP tools) to come back.** Argued: structured MCP outputs let scripts do more per turn and an abstraction layer makes commands auditable, unlike raw Bash. Source: [I deleted 90% of my harness](https://www.youtube.com/watch?v=AnUH-wLTizU).
