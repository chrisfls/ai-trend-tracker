---
title: "Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro"
url: https://www.youtube.com/watch?v=dhlpFrzDyoU
source: swyx
kind: video
published: 2026-12-11
words: 4254
tags: [review, testing, parallelism, workflow, harness, models]
signal: 5
read: full
---

A Kiro PM explains how the open-source Kiro Crew team reached 16,500 merged PRs since August 4 (3,000+ in one week; about 10% features, the rest tests, paper cuts and bug fixes). They did it by removing themselves as the feedback loop, adding an orchestrator, and replacing "fix every review comment" with blocking triage and a six-reviewer vote. Throughput numbers are self-reported.

## Ideas

- **Triage review findings into blocking and non-blocking.** Their first review agent's findings were all to be fixed, so each resubmit brought new comments, including on things already fixed, and the loop never ended. Now only things like a broken build block the merge, and renames "slide through". ([swyx](https://www.youtube.com/watch?v=dhlpFrzDyoU))
- **Gate merges on six single-vote reviewers, with a fast gate first.** A quick check that files are in the right folders runs before the reviews. Then two code reviewers from different model families (Anthropic, OpenAI or open-weight) to avoid a model gap, plus design (can an existing cache do this?), first-principles (is it the real problem?), UX (will a human know what to do with this error message?) and security. Each votes red or green; all green merges, otherwise a prepare-PR skill in the repo tries to resolve the issues. ([swyx](https://www.youtube.com/watch?v=dhlpFrzDyoU))
- **Own the review record, not the code.** They stopped reviewing code a long time ago. The humans check that the process ran as expected and the results are right, and if not they fix the review process. ([swyx](https://www.youtube.com/watch?v=dhlpFrzDyoU))
- **Get merge confidence from tests and spend about 20% of time on them.** He says quality has become a testing problem, since you can test every time in the same way and cannot look at everything. ([swyx](https://www.youtube.com/watch?v=dhlpFrzDyoU))
- **Put an agent on top of the agents to watch, unstick and replan.** Sessions per person went from 2-3 (parallel sessions), to 10-20 (memory, schedules, remote runs so schedules work with the laptop off), to 20-40 (an assembly-line pipeline that humans still had to unblock), to 50+ with "Ultra Mode", an orchestrator that defines the goal, starts work, watches for problems and unsticks things. It is still a developer preview behind a feature flag. ([swyx](https://www.youtube.com/watch?v=dhlpFrzDyoU))
- **Give agents a role that removes code, and apply the same to the roadmap.** A specific rule teaches agents to subtract, against over-engineering, and saying no to roadmap items keeps users out of the noise now that saying yes is cheap. ([swyx](https://www.youtube.com/watch?v=dhlpFrzDyoU))
- **Run a release gate after merge, and keep security checks always on.** An agent downloads the repo, installs it, runs it and checks core flows before release. Security runs hourly against guidance, daily as an AppSec review, and always-on as a pen-test agent. ([swyx](https://www.youtube.com/watch?v=dhlpFrzDyoU))
- ⚠️ **Redesign the process instead of bolting AI onto it.** An Amazon Stores study from June reports a median 4.5x velocity gain against each team's baseline for teams that changed how they worked, with some above 10x, after early 1.1-1.2x gains from adding AI only to code generation. Study details are not given in the talk. ([swyx](https://www.youtube.com/watch?v=dhlpFrzDyoU))
