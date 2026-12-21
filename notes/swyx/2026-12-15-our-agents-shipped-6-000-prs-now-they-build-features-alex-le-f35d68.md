---
title: "Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog"
url: https://www.youtube.com/watch?v=bQp756z71R0
source: swyx
kind: video
published: 2026-12-15
words: 9372
tags: [workflow, review, evals, memory, sandbox, parallelism, cost]
signal: 5
read: full
---

PostHog's "self-driving" system turns product signals (error tracking, session replay, tickets) into ranked reports and sandboxed PRs, with scheduled "scout" agents, rubric benchmarks and post-merge checks. The speaker reports about 3 million sandbox runs, one customer merging 3,099 PRs, and 1,600 company reports in a week.

## Ideas

- **Use separate isolated agents for review, validation and implementation, from different vendors.** Rule: a model never reviews its own code, validates its own findings or implements from findings it validated. Reviewers run in isolated sandboxes, validators on another vendor's model, and fixers separately. About 15,000 PRs merged this way with no serious incident; under 10% of raw findings survive. ([source](https://www.youtube.com/watch?v=bQp756z71R0))
- **Benchmark each agent with a rubric and run 20-30 variants before picking a model.** For the account-outreach scout they scored rubric items (checks against Salesforce data, date validity) and compared model/effort settings; one cheap model failed on financial tasks while medium and extra-high effort barely differed. At about 2-2.5 trillion tokens a month a 5% model gain matters. ([source](https://www.youtube.com/watch?v=bQp756z71R0))
- **Check follow-up after merge.** Every merged fix gets a cheap check, such as one CI call that the failing test stopped failing. If not fixed, the report reopens. They added it because they cannot trust one agent run across 10,000 organisations' codebases. ([source](https://www.youtube.com/watch?v=bQp756z71R0))
- **Hold issues about 15 minutes and group them before opening PRs.** Semantic grouping turns many reports of one problem into one report and one PR instead of hundreds. ([source](https://www.youtube.com/watch?v=bQp756z71R0))
- **Rank and cap what humans see.** A small neural net predicts which reports will be opened, actioned and fixed; the top 20 hit 58% for PostHog's own team versus 20% at random. Early customers abandoned inboxes with hundreds of reports. ([source](https://www.youtube.com/watch?v=bQp756z71R0))
- **Run scheduled scouts with markdown memory, and add a scout that watches the others.** About 90 scouts run in PostHog; they became useful once given long-term memory, stored as markdown files in long-lived sandboxes (an LLM wiki for bigger ones). A cheap check first, and only then a paid sandbox. An agent-feedback scout verified a CI secret-key leak another scout reported and merged a fix in about 40 minutes. ([source](https://www.youtube.com/watch?v=bQp756z71R0))
- **Ship reports as well as PRs.** At least half of customers want the verified problem and use their own agents to fix it. Stopped auto-merging a fully agent-made PR at the prompt and sandbox level; the humans still merge. ([source](https://www.youtube.com/watch?v=bQp756z71R0))
- **Build the code-review benchmark from real incidents.** They used 33 incidents (the causing PR and the fixing PR) and measured how many the reviewer would have prevented; a cheaper first pass is tuning against one PR with known bugs, with overfitting risk. ([source](https://www.youtube.com/watch?v=bQp756z71R0))
