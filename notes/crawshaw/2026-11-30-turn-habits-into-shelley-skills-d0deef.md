---
title: "Turn Habits Into Shelley Skills"
url: https://blog.exe.dev/turning-habits-into-skills
source: crawshaw
kind: post
published: 2026-11-30
words: 431
tags: [skills, workflow, subagents, context]
signal: 4
read: full
---

Shows turning repeated prompts into short-phrase skills and lists five of the author's: explainers, getting a branch ready, UI staging, a work log and an overnight summary.

## Ideas

- **Formalize a habit as a skill triggered by the short phrase you already type, such as "break it down", and have the agent write the skill for you.** The author prompted once ("make me a 'break it down' skill...") and now a commit explainer is one sentence. The agent can also scan your conversations to find habits. Source: [Turn Habits Into Shelley Skills](https://blog.exe.dev/turning-habits-into-skills)
- **Render explainers as self-contained interactive HTML in chat and patch the file in place (`v1`, `v2`, `v3`) instead of rewriting or flooding the chat.** Static HTML also makes sharing easy. Source: [Turn Habits Into Shelley Skills](https://blog.exe.dev/turning-habits-into-skills)
- **Encode a pre-review routine as a skill: "get it ready" fetches upstream main, squashes work into one commit on top, and starts subagents to review the diff for common LLM mistakes and security issues.** Source: [Turn Habits Into Shelley Skills](https://blog.exe.dev/turning-habits-into-skills)
- **Skills that read the agent's own history: "daily work log" summarizes from its SQLite conversation database and `git log`; "what changed overnight?" summarizes new upstream commits.** Also "stage the UI" starts a live preview to iterate without rebuilding the binary. ⚠️ Descriptions only, no results. Source: [Turn Habits Into Shelley Skills](https://blog.exe.dev/turning-habits-into-skills)
