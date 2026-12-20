---
title: "OpenAI Has Never Released a Model This Bad"
url: https://www.youtube.com/watch?v=T-R3u8RdkbA
source: matt-shumer
kind: pinnacle video
published: 2026-11-18
words: 3107
tags: [models, evals, workflow, review, hype]
signal: 2
read: full
---

Shumer pans GPT-6.2 Astra and Soul after weeks of testing: they stop to ask permission, over-engineer, don't check their own work, and resist prompting. He says he moved his subscriptions to Anthropic. Most of the video is a model review and one sponsor segment, with a few usable observations from his tests.

## Ideas

- **Run a watcher agent that unblocks runs stalled on needless questions.** Shumer set up a Fable agent looping 24/7 over his GPT runs, asking whether any were blocked on a dumb question and, if so, telling them to keep going. He says he shouldn't have needed it. ⚠️ No result is reported.
- **Make the agent look at its own work as a user would.** His meeting-notes app had a tiny start button on each meeting page, while the page looked as if it were recording, so he missed a whole meeting. He says other models take screenshots and use the app, and this one never checked.
- **Measure a harness change before and after, and revert what regresses.** He gave GPT-6.2 the job of making his agent harness cheaper and more capable. It could measure its performance, didn't, and made it costlier and worse, partly by replacing prompting with code, so tasks that used to work stopped working. He reverted nearly all the changes, and Fable completed the same task.
- **⚠️ Take ideas from one model and have another implement them.** He says Astra's rare brilliant ideas are worth keeping, but he would have Fable or Opus implement them. He adds that Opus and Fable, used as orchestrators with Astra as a subagent, threw its code out.
