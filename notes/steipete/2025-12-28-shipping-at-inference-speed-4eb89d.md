---
title: "Shipping at Inference-Speed"
url: https://steipete.me/posts/2025/shipping-at-inference-speed
source: steipete
kind: pinnacle post
published: 2025-12-28
words: 3441
tags: [workflow, harness, tools, context, skills, models, mcp-vs-cli]
signal: 5
read: full
---

End-of-year update from a heavy solo user: start everything as a CLI so the agent can close the loop, commit straight to main, keep docs the agent is forced to read, and run one default model at high effort.

## Ideas

- **Start every project as a CLI so agents can call it and verify the output, then build the UI on the proven core.** His YouTube summarizer was first a CLI (convert to markdown then summarize), and the Chrome extension followed in a day. Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
- **Build tools that let an agent consult a stronger model when stuck, and put the instructions in the global agent file.** His `oracle` CLI uploads files and a prompt to a top-tier model and keeps sessions retrievable; the agent triggered it by itself and he used it several times a day until a newer model cut that to a few times a week. Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
- **Keep per-subsystem docs in each repo's `docs/` folder and force the model to read them with a script (`docs:list`) plus global agent-file instructions.** Pays off more as projects grow; replaced pointing at markdown files in prompts and past-session tools. Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
- **Work linearly on main, never revert or checkpoint, and ask the model to change direction instead.** No worktrees (merge conflicts, extra state to track); solo only. Cross-reference projects with "look at ../vibetunnel and do the same for X" to scaffold new ones. ⚠️ Self-reported; he says it will not work in a bigger team. Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
- **Replace plan mode with a conversation, then say "build" or "write plan to docs/*.md and build this".** Plan mode "was a hack" for models that ignored prompts, so edit tools were taken away. Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
- **Pick the model by trying both on your tasks, not benchmarks; a slower model that reads many files first can finish sooner.** Codex sometimes took 4x longer than Opus but needed fewer fix-the-fix rounds; he runs one model at high effort ("very little benefit to xhigh"). A multi-hour refactor to Zig ran over 5 hours and several compactions in one shot from a two-sentence prompt. ⚠️ Anecdotal. Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
- **Raise tool output limits and set the auto-compact threshold to leave room for native compaction (`tool_output_token_limit = 25000`, `model_auto_compact_token_limit = 233000` for a 273k window).** Defaults silently truncate what the model sees; compaction works well enough that tasks run across many compacts and acts like a review. Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
- **Do not restart sessions for each task with current models; serialize tasks so sessions do not touch the same files.** A fuller context often speeds work since files are already loaded. Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
- **Automate chores as skills and notes in the global agent file: a skill for domains and DNS, one for frontends, a note on the private network so "go to my mac studio and update X" works; sweep several repos with one prompt.** Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
- **Skip issue trackers and slash commands; prompt the bug or idea immediately, and structure the codebase the way the model expects.** "I engineer codebases so agents can work in them efficiently"; he writes "commit/push" instead of `/commit`; the hard decisions left are language, dependencies and system design. ⚠️ Preference. Source: [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed)
