---
title: "/swarm is amazing (kinda)"
url: https://www.youtube.com/watch?v=XR8DKGE-fMM
source: theo
kind: video
published: 2026-12-19
words: 5797
tags: [parallelism, subagents, review, skills, sandbox, workflow]
signal: 5
read: full
---

Theo explains when a swarm (one parent thread spawning many threads or subagents) is worth it, and shows one run that landed 138 PRs from about six prompts. The rules: unbounded small parallel work, validation environments first, one model family in command with other families reviewing, and structured sweeps.

## Ideas

- **Use a swarm only for work with unbounded parallelism, many small independent tasks, such as hunting speedups.** Hard single bugs, planning and from-scratch builds are slower with a swarm. He says under 10% (perhaps 1%) of his work qualifies, yet a third to half of his PRs come from swarms. Don't fix an agent count: if you know the number, it isn't swarm work. [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
- **Give the agents validation environments before swarming.** Each spawned thread needs CPU, RAM and the platforms it must test (iOS simulators, Mac, Windows); he runs 20+ machines and spreads threads when one box runs out of CPU. Without validation you get unverified slop PRs; his bar is that PRs already carry video evidence. [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
- **Let the model family that commands the swarm also be the one it spawns; use other families to review, not to build.** He says models are trained to command their own family, and Fable commanding Astra or the reverse landed bad code. The model analogy is a coworker reviewing after you code. ⚠️ Asserted from observation. [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
- **Run a PR-sweep skill: score win (high/medium/low) and shipping risk separately, with a three-family reviewer panel.** Each family runs its own pass and delegates the other two in parallel; unanimous low-risk PRs get merged, duplicates and obsolete ones closed. "Low risk" is defined strictly as shipping the exact diff with no fix, test or caveat; green CI and bot approval don't count. A 10-PR sweep gave six to ship, three to hold, one duplicate to drop. [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
- **Make each spawned thread file a PR under "full stop" rules: get it reviewed and tested to the point of merge, then stop for the human.** He also requires a fixed vetting format from a second model: meaningful win? risks of merging now? more complexity than it's worth? [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
- **Re-run the hunt with a different model to find different wins.** Telling Neon at extra high to do another pass after the first model tapped out found more; he notes models rarely agree on the same fix, like engineers. The run landed 138 PRs. [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
- **Start from a vague "10x speedup exists, find it" prompt.** Run through Astra on Ultra, it found image decode and auto-resume speedups in about 12 minutes. ⚠️ Prompt is described as silly; the result is one run. [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
- **Use workflows, not roles, for subagents.** "Do one, then two, then three" encodes a pattern; "you are the design engineer" doesn't help on current models, and a reviewer should look for everything the model knows can be wrong. ⚠️ Asserted. [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
- **Split a separate dashboard thread out of the orchestrator.** He had one thread periodically build visualizers of the wins while the captain kept orchestrating, and prompted the parent to watch its children because child-to-parent sync was weak. [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
- **Put a safety net above the code before swarming: slow rollouts, feature flags or a nightly channel.** Swarms break things more often; T3 Code has about half a million monthly users. [theo](https://www.youtube.com/watch?v=XR8DKGE-fMM)
