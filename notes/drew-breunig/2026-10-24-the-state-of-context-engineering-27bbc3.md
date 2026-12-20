---
title: "The State of Context Engineering"
url: https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html
source: drew-breunig
kind: pinnacle post
published: 2026-10-24
words: 3658
tags: [context, harness, memory, skills, prompting]
signal: 4
read: full
---

A talk transcript on how context failures, poisoning, distraction, confusion and clash, persist as models change, and on the six fixes now built into harnesses. Newer long-horizon models add context inertia and weights-fighting, and the author predicts memory and skill decay as the next problem.

## Ideas

- **Reset context early instead of filling the window.** He starts looking at 200,000 to 300,000 tokens and resets before a big job. In the room, about half the audience let sessions reach a million tokens. For a user at 800,000 tokens with a "nerfed" agent his advice is "delete your context". The evidence is a paper in which instructions were followed less as contradictory examples accumulated, in every model, with Gemma 3 12B falling below half after a few. Gemini 2.5 repeated history actions once context passed about 100,000 tokens. [post](https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html)
- **Filter the tool and skill loadout per task.** An enterprise team's agents got much worse after 600 skills loaded for every engineer at startup. He implements loadout as a function that asks a small fast model, one tool at a time, whether the tool is needed, then keeps the top subset. ⚠️ A single anecdote. [post](https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html)
- **Use six fixes as a toolkit: augmentation, loadout, quarantine, pruning, offloading, summarization.** His DSPy example has an agent as a while loop plus a ReAct module, and about 16 lines of changes added the four fixes. Quarantine is a subagent as a tool with a blank history, pruning asks a small model whether each turn is still needed, and compaction can first let a small model pick the relevant subset before summarizing. Mind prompt caching when pruning. [post](https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html)
- **Clear context on a schedule and keep the artifacts.** For context inertia he cites Anthropic's Memento (note then clear every 1.5 hours), Fork-and-Flush and Tan's forgetting paper, where the forgetting variant jumps in score after each clear. [post](https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html)
- **Treat repetition and all-caps in a prompt as a sign of fighting the weights.** Claude Code's prompt repeats "make independent tool calls in parallel" many times because training environments were largely serial. Smaller models also botch the first Playwright MCP call because their training tools looked different. Expect to need strong steering where the model's training disagrees with your harness. [post](https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html)
- **Plan for strategic forgetting in long-lived skills and memory.** After six months with a Hermes agent he sees skills accumulate odd fixes, rediscover similar solutions and conflict with each other. He turns off chat memory because it mixes work and personal contexts. ⚠️ A prediction from one deployment. [post](https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html)
- **Decide what belongs in code and what the model decides.** He sees the field moving work from probabilistic model calls to deterministic code, and says improving context is cheaper and faster than a bigger model or more thinking. [post](https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html)
