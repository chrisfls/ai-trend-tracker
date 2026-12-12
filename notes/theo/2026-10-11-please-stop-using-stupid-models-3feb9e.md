---
title: "Please stop using stupid models"
url: https://www.youtube.com/watch?v=iBrAWpjXNxs
source: theo
kind: video
published: 2026-10-11
words: 5536
tags: [models, prompting, workflow, harness, evals]
signal: 4
read: full
---

Argues that a stronger model's value is a higher floor, visible only when prompts are wide (long, end to end), and that failures on long runs should be fixed in the code base.

## Ideas

- **Judge a model by how long it runs unattended and how likely the result works when a human returns, not by peak ability.** Failure compounds over time: a 5% failure per 10 minutes is about 73% fail over 4 hours versus about 50% at 3%. His own logs: median prompt 53s to 2m20s, p95 about 7 to 16 minutes. Sources: https://www.youtube.com/watch?v=iBrAWpjXNxs
- **Prompt wider: give the vague bug report or screenshot, and ask for fix, test, video proof, PR and babysitting.** Drop file names from prompts and let the agent find them. Maintainer-style PRs with embedded video merged quickly. Sources: https://www.youtube.com/watch?v=iBrAWpjXNxs
- **Use long overnight runs to expose obstacles, then fix the code base, not the prompt.** Quoted view: a speed bump hit every two hours shows up faster in long runs; if a new developer would fail in the repo, so will an agent. A teammate spent 3-4 days refining skills from traces and now lands PRs from one prompt. Sources: https://www.youtube.com/watch?v=iBrAWpjXNxs
- **Reset your prompt set when a new model lands by retrying previously failed prompts.** Otherwise your expectations stay lowered by old failures. Sources: https://www.youtube.com/watch?v=iBrAWpjXNxs
- **Ask the agent why it went wrong; it reveals the signals and files it followed even if not the true cause.** Sources: https://www.youtube.com/watch?v=iBrAWpjXNxs
- ⚠️ **Stop watching the agent run.** Poll in the video favored "almost never watch"; asserted that watching just wastes time. Sources: https://www.youtube.com/watch?v=iBrAWpjXNxs
