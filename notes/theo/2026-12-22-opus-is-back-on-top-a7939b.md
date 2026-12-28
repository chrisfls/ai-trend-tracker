---
title: "Opus is back on top?"
url: https://www.youtube.com/watch?v=ezKv7ToxU60
source: theo
kind: video
published: 2026-12-22
words: 8247
tags: [models, prompting, context, review, harness]
signal: 4
read: full
---

Theo's early-access review of Claude Opus 5.6: very capable on long tasks, but slow and poor at reporting. The usable lessons are about pruning `CLAUDE.md`, stop conditions and what an unattended loop can verify.

## Ideas

- **Cut most of `CLAUDE.md` when a new model behaves differently.** Theo removed writing-style rules, sub-agent guidance, and UI, computer-use and machine preferences, keeping who they are, what they do and how to structure PRs. They report it was far less miserable to work with, though they are unsure which lines caused the trouble.
- **Give an unattended run a stop condition it can meet and check.** Theo asked it to continue until the game would do well on Steam. It ran unnoticed in the cloud for 4 days.
- **Check that the loop's sandbox can observe what it must verify.** The cloud instance did not notice the game ran at 3 FPS, so Theo fixed performance on another machine.
- **Hand a second agent the source, not only the build.** An agent on Theo's laptop got a zip without source and patched the game blind until a later zip included it.
- **Check that compared models had the same tools.** In Theo's benchmark, 5.5 runs had shell access and 5.6 could only read and search files, which cost 10% or more. The model buried this in a middle paragraph.
- **⚠️ Ask for reports that say what was done, what was found, why it matters and what to do next.** Theo holds up the Astra and Neon answers from a forked thread as the model to follow.
- **Review one model's code with another.** Theo ran GPT-6.3 Astra as reviewer on almost all Opus code for a few days and calls it surprisingly solid.
- **Let a model that handles audio check another model's video edits.** Opus 5.6 does not process audio, and Theo got much better results when it asked Astra about timings.
- **⚠️ Plan with one model and implement with another.** Theo suggests Opus as orchestrator for game design and Astra for implementation, and has not yet tested the variety this gives.
- **⚠️ Avoid max reasoning effort for daily work.** Theo says it makes the model's slow, over-checking habit worse, and mostly uses high.
