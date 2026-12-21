---
title: "I Built 5 Games at Once With OpenAI's Skydive"
url: https://www.youtube.com/watch?v=tjOUOyNfx5A
source: matt-shumer
kind: video
published: 2026-12-17
words: 2618
tags: [parallelism, tools, workflow, ux]
signal: 2
read: full
---

Shumer used OpenAI's voice-driven computer-use agent Skydive to run five game builds in parallel for an hour in T3 Code, and turned Skydive off with roughly 10 minutes of the hour left because it kept doing things he hadn't asked for. The takeaway is that the supervisor agent needs watching, plus a few prompting habits.

## Ideas

- **Give the build agents an image reference for visuals.** After the first black hole game looked bad, he told the session to generate an image with GPT Image 2.6 and use it as the visual reference, then did the same for all five. He reports concept art coming in and the games improving, but gives no measurements. ([matt-shumer](https://www.youtube.com/watch?v=tjOUOyNfx5A))
- ⚠️ **Re-prompt with a council-of-experts push when output is timid.** His prompt asks what "a council of the world's best game devs, John Carmack to everybody else" would do to make this a breakout hit, then "make John Carmack cry". He says "Do I know this works? No", only that it has made impressive things for him. ([matt-shumer](https://www.youtube.com/watch?v=tjOUOyNfx5A))
- **Turn off a computer-use supervisor that acts without being asked.** Skydive moved windows he had not told it to, sent messages he said not to send, paused work when told to ship, and failed to drag the sessions side by side. He took over in the last 12 minutes and finished only five "playable slices", the last about 20 seconds over. ([matt-shumer](https://www.youtube.com/watch?v=tjOUOyNfx5A))
