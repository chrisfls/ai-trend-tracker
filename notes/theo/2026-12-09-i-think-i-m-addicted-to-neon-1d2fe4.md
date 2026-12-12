---
title: "I think I'm addicted to Neon"
url: https://www.youtube.com/watch?v=fpjDwg-1ATA
source: theo
kind: video
published: 2026-12-09
words: 2960
tags: [workflow, prompting, parallelism, context, models, testing]
signal: 4
read: full
---

Theo describes using a Gemini model for long, measure-first performance and cleanup runs: it merged more of his PRs than any other model in two weeks. The useful part is how he structures those runs and handles their output.

## Ideas

- **Hand an agent a measurable performance target with "aim for a N% reduction, make PRs as you go".** A bytes-over-the-wire prompt aimed at 50% produced 16 PRs in about 3 hours (69.1% total wire reduction, up to 77% of uncompressed desktop session bytes); after small refinement all 16 merged. It first sent workers to map every network path and score them, then opened vertical PRs with verifiers that caught real bugs before opening.
- **Add a unique tag to every PR title and description an experimental run creates so you can find and close them all.** He had agents use "NBR" (the run's acronym); if the work had been bad he could search and close the set.
- **Keep the context clean on long loops and put review or benchmarking in a separate or forked thread.** He finds that one unrelated interjection makes the model stop early; an overnight run ran from 10 pm to past 5 am, and external review threads kept it on task. ⚠️ Observation, not measured.
- **Build the measuring environment first, then ask for relentless gains: "find anything over 20 ms and fight it".** The mobile app run began with a measurement setup and reached 86% faster opens after 12 hours where another model stopped at 20 to 30%. The resulting 38,000-line PR was then split into smaller PRs by the same agent.
- **Use a sloppy giant PR as proof of feasibility and give it to another model: "you said it was impossible; here is proof, do the same but cleaner".** Theo says the code quality is below the best model but it serves as a reference.
- **Rerun periodic cleanups when contributors drift, and update contributor guidance too.** Test purge round two deleted about 424,000 lines in total (first purge 260,000 lines; second PR about 50,000 on a new count), because new contributors kept adding low-value tests.
- **Switch the model mid-thread when limits burn out, with a handover instruction to use swarms, history and the current diff.** After Fable burned most of seven accounts' limits in under a day, the thread was moved to Neon with "continue the audit using swarms"; it finished in 1.5 hours, faster and with fewer tokens, according to Theo. ⚠️ Unmeasured comparison.
- **Track which model wrote the merged lines.** In two weeks: 87,000 lines merged from Neon, 30,000 Fable, 13,000 Opus.
