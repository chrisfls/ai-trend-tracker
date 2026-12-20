---
title: "How I use AI in 2026 (Coding, Writing, Learning, Assistant-ing)"
url: https://blog.sshh.io/p/how-i-use-ai-in-2026-coding-writing
source: shrivu-shankar
kind: pinnacle post
published: 2026-08-17
words: 2017
tags: [workflow, planning, evals, cost, harness, skills]
signal: 4
read: full
---

Shankar describes his personal setup: a single-stage "build and verify" run from a hand-written plan for coding, interactive HTML pages for learning, and a long-running background assistant. He also reports his costs. The evidence is his own usage, with few numbers.

## Ideas

- **Move the work into one plan and run the agent once.** He writes a paragraph `CONCEPT.md`, has an agent flesh it out with questions, converts it to `TECH_PLAN.md` with a budget and keys, then prompts "Build and verify TECH_PLAN.md" and lets it run 4 to 48 hours. He says 95%+ of the code comes from that run, and that many vibe coders get 5% from the first prompt, which he thinks underlies their problems.
- **Throw away a wrong run and add constraints to CONCEPT.md.** He treats the build as binary: no pairing, no reading the agent's chat, and if the output is wrong he discards it and tightens the concept.
- **Keep side-project agents vanilla.** He runs stock Codex and Claude Code with no custom skills, plugins or settings and no designed subagent workflows, since he sees those as training wheels for pair-programming workflows.
- **Reuse each single-stage prompt as a harbor-style eval.** He says the project history becomes a set of real-work evals he can run against new model releases, and he round-robins Codex and Claude Code for the first implementation.
- **Cap user-facing words in the plan.** "This entire app may only have 500 user-facing words" is, he says, the most effective way to keep text readable, better than "simplified English" or "be concise".
- **Read results, not code.** He reads the file tree and entry points, asks for an `.html` explainer of any core algorithm, and digs into source only when he suspects the implementation cheated.
- **Start builds in auto mode at set times and skip remote-control features.** He launches at about 7 am and 9 pm and says needing to pair on intermediate output is an anti-pattern.
- **Run a background assistant from a custom skill with `/loop`.** `claude --dangerously-skip-permissions "/start-ops-team"` in tmux on a Mac Mini loads a skill with operating principles, a markdown directory layout and subagent hints, and uses `/loop` to run for weeks. It contacts him at most once a week, keeps a runbook for triaging LinkedIn DMs into coffee chats, and escalates edge cases in that message. He built `brw` for parallel browser automation because most tasks have no MCP.
- **Route API spend through subscriptions.** His monthly spend fell from $800 to $500 by consolidating on Claude Code Max 20x and ChatGPT Pro 20x, which he says would cost about $6,000 a month at API prices (napkin math).
- **Learn from papers with generated interactive `.html` playgrounds.** He feeds a paper to Claude or Codex, asks for a playground that explains what's novel given what he already knows, and iterates with follow-ups.
