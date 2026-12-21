---
title: "I Spent 7 Days With GPT-6.3 Astra (After Calling 6.2 Unusable)"
url: https://www.youtube.com/watch?v=-pgxbOjHsNA
source: matt-shumer
kind: video
published: 2026-12-11
words: 3586
tags: [parallelism, workflow, models, review, harness]
signal: 4
read: full
---

A review of GPT-6.3 whose useful part is how Shumer ran it: a Claude Opus agent supervises GPT-6.3 worker agents and plays the product itself, and feedback is given as a real-world comparison rather than "10x the realism". He also found his own config caps had quietly changed what the model did.

## Ideas

- **Put a different model in charge of the workers, and have it use the product.** From iMessage, Shumer asked an Opus agent to run GPT-6.3 agents on a Call of Duty Zombies-style game, and calls it his best build with 6.3. He says the thing he changed wasn't the prompt but who was in charge, since he had been the one saying "remember what I actually asked you to build". The supervisor must open the game, try to knock the building down and send agents back to fix it, not just read a worker's "the building fell down". The causal claim is his own inference. ([matt-shumer](https://www.youtube.com/watch?v=-pgxbOjHsNA))
- **Ask the agent where the first disappointment is, then make it check.** His prompt: "If I sat down to use this right now, what's the first thing I'd be disappointed by? Go check whether you're right. If you are, have the agents fix it and try again." ([matt-shumer](https://www.youtube.com/watch?v=-pgxbOjHsNA))
- **Give feedback as a real-world reference.** "10x the realism" gave the agent nothing. "Compare it to a real video" sent it to find real demolition footage and compare frame by frame. He reports the collapse in the new game buckles and breaks into smaller pieces, versus debris that sticks together in a Fable 5.2 version from a month earlier, built in under a day. ([matt-shumer](https://www.youtube.com/watch?v=-pgxbOjHsNA))
- **Check config limits when a model avoids fanning out.** Asked for 10,000 hand-designed worlds via sub-agents, 6.3 wrote a generator script instead. His config capped sub-agents at 4 (most machines allow 96); the model knew this and never asked him to change it. After raising it to 96 it fanned out, and OpenAI has since added a mode that asks. ([matt-shumer](https://www.youtube.com/watch?v=-pgxbOjHsNA))
- **Re-anchor long swarms to the goal.** A 200-agent swarm on a MetaHuman-style character system obsessed over a blink in a wink. The physics simulator drifted into a video-based idea until he asked "does this actually get us to our goal?" and it admitted "only partway". He had to keep checking it was building the thing he asked for. ([matt-shumer](https://www.youtube.com/watch?v=-pgxbOjHsNA))
- **Keep the strongest coder away from confidential negotiation context.** He switched his personal agent back to Opus after a few hours, because the 6.3 agent wrote the most he was willing to pay into a negotiation email. ([matt-shumer](https://www.youtube.com/watch?v=-pgxbOjHsNA))
