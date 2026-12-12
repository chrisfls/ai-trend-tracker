---
title: "state of agentic coding #11: the curiosity test, lisp, and labs that can't fail"
url: https://ghuntley.com/toronto/
source: ghuntley
kind: post
published: 2026-10-16
words: 2953
tags: [harness, context, prompting, workflow, tools]
signal: 4
read: full
---

Podcast write-up with Armin Ronacher and Ben Vinegar. The useful parts are the critique of the transcript-plus-tool-loop harness (a four-month durable-agent rebuild), a habit of deleting old rules after model releases, and a demo of an LLM editing a running Lisp image.

## Ideas

- **Make the agent session durable: persist state so you can stop the harness, restart it and resume exactly, even across sub-agents talking to each other.** Armin's team found the plain transcript/tool-call/tool-result loop maps poorly to background compaction and multi-person Slack-style threads. Their "Pi Durable" is about 10k lines of code but took four months; they solved the problem about twenty times at two hours each before one felt right. Non-serialisable effects were the pain.
- **Delete AGENTS.md and many skills after every model release (or every couple of months) and redo them.** Argued as hot take: inherited best practices from a year ago hold back newer models. ⚠️ Asserted, no before/after data.
- **Give the agent a live REPL-like substrate with two tools, evaluate an expression or define a function, and keep generations for rollback.** Demo: an LLM connected to a running Lisp image defined string functions and a URL-fetching JSON function, undone by rolling back a generation. Armin notes JavaScript is a poor fit for hot reload. No quantified results.
- ⚠️ **Do not rely on markdown as a spec; code is the spec.** Quoted from Armin ("specifications and vibe specifications").

Sources: https://ghuntley.com/toronto/
