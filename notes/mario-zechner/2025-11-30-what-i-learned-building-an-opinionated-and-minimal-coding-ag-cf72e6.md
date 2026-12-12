---
title: "What I learned building an opinionated and minimal coding agent"
url: https://mariozechner.at/posts/2025-11-30-pi-coding-agent/
source: mario-zechner
kind: pinnacle post
published: 2025-11-30
words: 6835
tags: [harness, tools, context, subagents, planning, evals, security]
signal: 5
read: full
---

Mario Zechner explains the design of pi: a sub-1000-token system prompt, four tools, full YOLO mode, and deliberate omissions (todos, plan mode, MCP, background bash, sub-agents), replacing each with files, CLIs or tmux. Reports a Terminal-Bench 2.0 run.

## Ideas

- **Shrink the system prompt and toolset: read, write, edit, bash only, under 1000 tokens combined.** He argues frontier models are RL-trained on coding agents already; a Terminal-Bench 2.0 run (five trials per task, Claude Opus 4.5) placed pi competitively against native-model harnesses, and Terminal-Bench's own minimal tmux-only agent also holds its own.
- **Replace built-in todos with a `TODO.md` the agent edits, and plan mode with a `PLAN.md`.** Models get confused by extra tracked state; files are visible, editable together, shareable across sessions and versionable. If you need read-only, restrict tools (`pi --tools read,grep,find,ls`).
- **Use tmux instead of background bash.** The agent debugged a crashing C program in LLDB inside tmux, and he can join the same session; no built-in process tracking needed.
- **Avoid mid-session sub-agents for context gathering; do it in its own session and save an artifact for a fresh session.** Sub-agents are black boxes; models under-read files so you must see what was read. Valid uses: a custom slash command that spawns the agent via `pi --print` for code review and reports findings. ⚠️ He calls parallel feature sub-agents an anti-pattern, asserted.
- **Read-and-use CLIs with READMEs instead of MCP (progressive disclosure), with mcporter as fallback.** Same case as his MCP post (13.7k and 18k token servers).
- **Treat permission prompts as security theater and run YOLO, relying on containers when needed.** His reasoning: once the agent can write and run code with network access, exfiltration cannot be prevented; ⚠️ assertion, no tests.
- **Split tool results into an LLM part and a UI part, validate tool arguments with schemas, and keep session logs documented and post-processable.** Design notes from pi-ai; also cross-provider context handoff, aborts through tool calls and cost tracking best effort.

Sources: https://mariozechner.at/posts/2025-11-30-pi-coding-agent/
