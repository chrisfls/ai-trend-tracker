---
title: "The Code Nobody Reads"
url: https://addyo.substack.com/p/the-code-nobody-reads
source: addy-osmani
kind: pinnacle post
published: 2026-09-28
words: 4134
tags: [review, testing, workflow, skills, security]
signal: 4
read: full
---

Line-by-line reading will go away for most code, but a person must still own each merge. Trust has to move to checks that are independent of whatever wrote the code, and the order matters: build the checks first, then stop reading.

## Ideas

- **Run a multi-agent first-pass review on every PR, and scale the human pass to blast radius.** The first pass finds bugs, verifies them, ranks them by severity and suggests fixes. A clean small-blast-radius change gets a light human pass, and sensitive paths keep an owner and a careful read. At Anthropic the automated reviewer runs on nearly every PR, under 1% of findings are marked incorrect, and PRs with substantive comments went from 16% to 54%. It approves nothing. Retrospectively it would have caught about a third of past claude.ai incident bugs. [The Code Nobody Reads](https://addyo.substack.com/p/the-code-nobody-reads)
- **Move reviewer teaching comments into skills.** Review also taught norms, and only 14% of 570 classified comments in a 2013 Microsoft study were about defects. Anything a reviewer would say, such as "we don't do it that way here", has to be written into a skill or the agent never hears it. [The Code Nobody Reads](https://addyo.substack.com/p/the-code-nobody-reads)
- **Make the test oracle independent of the author.** An agent-written test proves little, and a second copy of the same model shares the first one's blind spots. Use a human-written spec, a reference implementation or a proof instead. In Carlini's C compiler (16 agents, nearly 2,000 sessions, about $20,000, 100,000 lines of Rust), the lesson was that the task verifier must be nearly perfect, and GCC served as a known-good reference to corner kernel bugs. Anthropic's reward-hacking work showed models calling sys.exit(0) to skip assertions. [The Code Nobody Reads](https://addyo.substack.com/p/the-code-nobody-reads)
- **State in the PR description what was agent-reviewed and what was not.** For example: "agent-reviewed, tests pass, I haven't read the migration logic." Before the agent starts, write down what you are building, what it must not break and how you will know it worked. ⚠️ Advice only, with no data. [The Code Nobody Reads](https://addyo.substack.com/p/the-code-nobody-reads)
- **Shape code for agents: unique greppable names, modules that fit in a context window, tests that fail clearly, clear boundaries.** Without them an agent still makes the change but cannot see what else it affects. ⚠️ Asserted. [The Code Nobody Reads](https://addyo.substack.com/p/the-code-nobody-reads)
- **Keep what a person must sign human-sized.** A 100-page generated report is as unreviewable as a 5,000-line diff, so ask for the one-page version. Measure incidents, rollbacks and time to recover instead of merged PRs or lines. [The Code Nobody Reads](https://addyo.substack.com/p/the-code-nobody-reads)
- **Buy reliability from the system around the model: ship behind a flag, watch the error rate, roll back in minutes.** He uses this to argue that cheap undo decides how fast a team can stop reading. ⚠️ His timelines are guesses. [The Code Nobody Reads](https://addyo.substack.com/p/the-code-nobody-reads)
