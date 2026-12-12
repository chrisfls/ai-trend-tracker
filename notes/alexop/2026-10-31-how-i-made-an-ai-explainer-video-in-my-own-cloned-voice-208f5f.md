---
title: "How I Made an AI Explainer Video in My Own Cloned Voice"
url: https://alexop.dev/posts/ai-explainer-video-with-my-cloned-voice/
source: alexop
kind: post
published: 2026-10-31
words: 985
tags: [workflow, subagents, tools, evals]
signal: 3
read: full
---

Walkthrough of having Claude Code clone a repo, explain it, then build a narrated video in one session (HTML scenes rendered deterministically, a locally cloned voice, and a second subagent polishing).

## Ideas

- **Verify generated output with numbers the agent can check: transcribe every take again and keep the one where every word is present.** Each line was generated three times with different seeds; the agent cannot hear, so it measured loudness, silence gaps and transcripts, and the author judged the voice.
- **Hand a finished artifact to a fresh subagent for polish with explicit "do not touch X" constraints.** An Opus subagent added transitions and 61 sound effects without touching voice or timing, and found a sound-sync bug (glitch sounds up to three seconds off) the author never noticed.
- **Write the pipeline as deterministic render from code (HTML scenes with paused timelines, `hyperframes check`, snapshot contact sheets).** The agent iterated on checks and snapshots, author only gave feedback.
- **Ask the agent to explain unfamiliar code (clone to a temp folder and explain) with follow-up questions until you can explain it back.** Anecdote only.

Sources: https://alexop.dev/posts/ai-explainer-video-with-my-cloned-voice/
