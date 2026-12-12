---
title: "Just Talk To It - the no-bs Way of Agentic Engineering"
url: https://steipete.me/posts/just-talk-to-it
source: steipete
kind: pinnacle post
published: 2025-10-14
words: 4444
tags: [workflow, parallelism, mcp-vs-cli, prompting, harness, subagents]
signal: 5
read: full
---

A solo builder's check-in: run 3-8 agents in one folder, keep prompts short, and prefer clis, plain talking and refactor days over plan modes, subagents, MCPs and extra harnesses.

## Ideas

- **Run several agents in parallel in the same folder (3-8 in a terminal grid) and let each commit atomically only the files it edited.** He tried worktrees and PRs and reverted; one dev server lets him click through many changes at once. A `/commit` command says multiple agents share the folder and to commit only your changes so the model does not revert others' edits when a linter fails. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
- **Gauge a change's "blast radius" before sending, avoid several large changes at once, and interrupt freely.** If a task takes longer than expected, press Escape, ask "what's the status", then steer or abort; file edits are atomic and models resume; "give me a few options before making changes" when unsure. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
- **Replace most MCP servers with CLIs: name the CLI, the agent runs it, reads the help output and the context cost is zero.** The GitHub MCP burned about 23k tokens (earlier almost 50k) versus the `gh` CLI at no context tax; the author wrote five MCPs himself and keeps only a browser-devtools one; for his site he issues API keys so the model can `curl` endpoints. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
- **Use `tmux` for background processes ("run via tmux") instead of custom harness features or agent-file instructions.** Solved stuck dev servers and deadlocked tests. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
- **Skip subagents, plan modes and persona prompts; use separate terminal panes for research to keep control over the context, and for planning just write "let's discuss" or "give me options".** He argues a "you are an AI engineer" subagent is context poison; docs, examples and do/don't lists help instead. ⚠️ Opinion, tied to the model he uses. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
- **Set aside about 20% of time for agent-run refactoring and use real tools: `jscpd` for duplication, `knip` for dead code, lint plugins, split large files, add tests and comments on tricky parts, update dependencies.** Good for low-focus days; agents do all of it. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
- **Keep prompts to 1-2 sentences plus a screenshot (in at least half of his prompts).** The model finds matching strings in the code from a screenshot; he writes with voice dictation. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
- **Let the agent grow the agent file by asking it to add a concise note whenever something goes wrong, and prune it on model upgrades.** His ~800-line file is "organizational scar tissue" written by the agent; he deleted Tailwind 4 guidance once newer models knew it; avoid all-caps threats with GPT-class models; symlink `Agents.md` to `claude.md`. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
- **For tricky features, write a spec in conversation, get a second opinion from a stronger model, paste back the useful parts, then keep building in the same context instead of resetting.** He says resetting adds about 10 minutes of re-reading; for UI work he under-specifies and iterates, queueing changes. ⚠️ Self-reported. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
- **Queue "continue" messages for long refactors, and ask for tests in the same context right after each feature or fix.** Tests written in context tend to find bugs in the implementation; add "add code comments on tricky parts" to preserve intent. Source: [Just Talk To It](https://steipete.me/posts/just-talk-to-it)
