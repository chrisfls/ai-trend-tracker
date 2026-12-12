---
title: "Stop Searching For the Perfect Model"
url: https://www.youtube.com/watch?v=TWoS5Nmyoc8
source: theo
kind: video
published: 2026-11-16
words: 6202
tags: [skills, review, subagents, parallelism, cost]
signal: 5
read: full
---

Instead of routing tasks to the "right" model, Theo has the working agent call a council of models from different families to review its change and score it; the agent may not stop until every score passes a stated threshold. He gives numbers from 144 real review scores and the failure modes (token burn, runaway review loops).

## Ideas

- **Write a "council" skill: the working agent spawns reviewers from different model families (each in its own harness), has them run the code and ask the parent questions, and score the change 1 to 10.** Same-family models act like the same person at different times of day. Across 144 real reviewer scores, the author's own agent began at 7.4 and averaged 8.9 after two or more rounds; two other reviewers rose from 7.7 and 7.6 to 9.1. Only 21 started below 7 and 2 ended below 7; 128 ended at 9 or higher. Findings include three real security holes in a guest-share feature and stuck-turn races that one author's agent scored 5/10 at first and 9/10 after three rounds.
- **Put the stop condition in the prompt as a verification clause ("council 9.5"): work is not done, and the human is not bothered, until all reviewers score at or above the number.** Paired with a "full stop" skill (do everything to produce a mergeable PR, stop just before merging), he reports about an 80% chance a thread's PR can merge on first look. ⚠️ Self-reported.
- **Cap the review loop: add a maximum round count, a "tap out if running in circles" rule, and "do not let repeated reviews cause scope creep".** Without it, three threads ran 50+ loops, one spawned 600+ subagents over 20 rounds and grew a 1,000-line PR to 20,000. Opus honours the cap; GPT-family reviewers keep squashing nits. Lowering reviewer effort from X-high to high is his next fix.
- **Give reviewers different roles and different rubrics, including a person-fit score.** A deleter model removed useless tests and a reviewer model found deletions that dropped bug-guarding tests and restored tests that could not fail. He also scored PRs on severity, future-problem risk and "how likely to annoy me", or on a named person's likely approval, using public writing about that person.
- **Add a jester reviewer whose score is ignored and whose odd behaviour is logged under a searchable tag.** Cheap way to gather evidence about a weak model without letting it steer. Note the cost: council burns subscription tokens (a weekly limit hit in 2 to 3 days), so it only makes sense on flat-rate plans, not API pricing.
