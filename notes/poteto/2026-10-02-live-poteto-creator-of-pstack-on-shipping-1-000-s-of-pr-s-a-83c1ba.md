---
title: "LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX"
url: https://www.youtube.com/watch?v=MN9dGgmLyso
source: poteto
kind: pinnacle video
published: 2026-10-02
words: 12081
tags: [harness, testing, review, parallelism, skills, workflow]
signal: 5
read: full
---

Interview with the author of a skills plugin about climbing a 'trust ladder' with agents: invest in the environment (lint rules, verification skills, CLIs) until agents merge their own PRs, then add outer-loop triggers.

## Ideas

- **Make verification the first skill: give the agent hands and eyes (run the app, Chrome DevTools protocol, traces) so it can iterate without you as proxy.** Author built it first at his new job and says it let him climb the trust ladder; each app has an auto-maintained verification skill; it enabled hill-climbing on performance work. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
- **Turn each correction into an environment change (lint rule, convention, framework restriction) instead of a prose rule.** Examples: an internal Next.js-like Electron framework with restrictive lint rules and one feature-per-directory convention; early app had eight 10,000-line god files before this. Principle: observe how agents fail, then constrain the space like type narrowing. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
- **Extract deterministic parts of a skill into a CLI wrapper and leave only judgment to the agent.** Agents rebuilt verification scripts differently each run, wasting tokens and time; one shared CLI (Playwright/CDP glue) is reused, testable, and also used for codemods and migrations. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
- **Sample, don't review everything: inspect a daily sample of merged PRs and fix the environment when multiple agents repeat the same shortcut.** Author has agents merge their own PRs and reviews the commit history after landing; a full-autopilot mode spawns many verifier agents per PR that fuzz the running app, token-heavy but tunable down to one verifier. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
- **Split inner loop and outer loop: connectors (Slack, email, Linear, X) feed triage into coordinator agents that spawn subagents.** Author runs 10+ 'chief of staff' coordinators on areas such as performance and user bugs, so he is not the context proxy. Verifiability of the domain decides how far this works; one-way-door domains are harder. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
- **Queue recurring scans into a document for human pattern review instead of spawning a fix agent per finding.** Example: an agent appends React foot-gun patterns to a file; he reviews every couple of days and sees duplicates. A coordinator also groups related bug reports so duplicate fixes aren't made. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
- **Mine your own past transcripts for corrections and turn them into skills or lint rules; use a recall skill to carry context into a new chat.** Author says transcripts are the real process materialised. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
- **Write skills as workflows, not implementation details, and expect them to shrink as models improve.** Author's claim: last year's skills contained exact commands; now delete those parts. ⚠️ Prediction, not measured. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
- **Use a tautology-avoidance rule against useless agent tests.** Both host and guest name the single word 'tautological' as a compact instruction; ⚠️ asserted effect. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
- **Prefer domain expertise in prompts: express intent clearly.** ⚠️ Author asserts the bottleneck is intent transfer, not the agent. Source: https://www.youtube.com/watch?v=MN9dGgmLyso
