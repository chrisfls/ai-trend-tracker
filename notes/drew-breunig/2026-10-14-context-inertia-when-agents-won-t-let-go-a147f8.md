---
title: "Context Inertia: When Agents Won't Let Go"
url: https://www.dbreunig.com/2026/10/14/context-inertia.html
source: drew-breunig
kind: pinnacle post
published: 2026-10-14
words: 1439
tags: [context, harness, memory, workflow]
signal: 5
read: full
---

Long-running agents fixate on a hypothesis or goal and keep pursuing it after the evidence says to change course. Four teams in ten days found the same fix: periodically clear the context and keep the work as files.

## Ideas

- **Reset the context on a timer and carry only a short note and the work files.** In Anthropic's Memento harness each agent runs to a fixed timeout (1.5 hours in one experiment), writes a short note, and a fresh agent inherits the codebase, the environment and the note, nothing else. The motivating failure was a Qwen agent debugging package versioning for hours when the real bug was an endpoint incompatible with the grader API. [post](https://www.dbreunig.com/2026/10/14/context-inertia.html)
- **Wipe the slate and keep only the best solution as files.** In "Scaling Discovery Requires Forgetting" (Tan et al.), stalled autoresearch runs that could forget gained 4.5% to 9.2% over the next 30 proposals, and those that could not gained under 2% at up to twice the cost. The agents had anchored to their past attempts and made fewer, smaller edits. [post](https://www.dbreunig.com/2026/10/14/context-inertia.html)
- **Do not rely on compaction to fix inertia.** Fork-and-Flush found that the fixation "persists despite periodic compaction", since compaction preserves the current task and in-progress work. Its baseline runs on one task plateaued anywhere from 68.3 to 100.0 despite spare budget. Use context quarantine and offloading instead. [post](https://www.dbreunig.com/2026/10/14/context-inertia.html)
- **Watch for idle spinning in long loops.** In the Stateless Language Agents paper, a CORAL-harness model found its last improvement after 231 million tokens, and 98% of its final 1,500 turns made no tool calls. In Tan's runs, thinking tokens per turn fell 75% as sessions grew. [post](https://www.dbreunig.com/2026/10/14/context-inertia.html)
- **Check the context before a long job and when the model flails.** He types `/context` before sending long-running jobs, treats odd writing as a trigger, and says a reset often fixes weird behaviour. He also built a Pi plugin that watches for bad behaviour with a small decision model. ⚠️ Personal habit, with no measurements. [post](https://www.dbreunig.com/2026/10/14/context-inertia.html)
