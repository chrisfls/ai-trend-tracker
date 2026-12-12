---
title: "AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind"
url: https://www.youtube.com/watch?v=G1vNAkHrKIQ
source: swyx
kind: video
published: 2026-12-09
words: 5288
tags: [ux, tools, harness, models]
signal: 2
read: full
---

A tour of Gemini audio models (smart transcription, speech generation, the Live API, music generation) and how a voice front end can delegate work to a remote managed agent.

## Ideas

- **Put a real-time voice model in front of a remote agent via tool calls and narrate the agent's streamed progress back.** The Live model calls out to the managed agent, then injects its thinking and file-edit updates into the conversation; shipping in Antigravity. Demonstrated with a music generation task. Source: [AFK Engineering (Part 3)](https://www.youtube.com/watch?v=G1vNAkHrKIQ).
- **Add capabilities a managed agent lacks (audio) through skills, a script and a credential.** The sandbox is plain Linux, so a skill plus a transcription script lets it process voice notes. Source: [AFK Engineering (Part 3)](https://www.youtube.com/watch?v=G1vNAkHrKIQ).
- ⚠️ **Prefer a cascaded voice pipeline (transcribe, reason, speak) for enterprise work.** The speaker says native audio is a black box while a cascade lets you benchmark, observe and rewrite each stage; asserted. Source: [AFK Engineering (Part 3)](https://www.youtube.com/watch?v=G1vNAkHrKIQ).
