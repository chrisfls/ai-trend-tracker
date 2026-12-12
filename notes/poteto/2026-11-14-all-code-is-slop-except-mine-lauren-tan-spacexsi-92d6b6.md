---
title: "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI"
url: https://www.youtube.com/watch?v=O_zcc6Xl12g
source: poteto
kind: pinnacle video
published: 2026-11-14
words: 2848
tags: [harness, testing, review, security, workflow, skills]
signal: 5
read: full
---

Conference talk with reported numbers on shipping thousands of agent PRs a month: encode constraints in code, ban nuance-prone APIs and comments, and make verification artifacts the review surface.

## Ideas

- **Fix agent mistakes in layers: deterministic code first (API design, lint, types, tests), then verification, then prose last.** Author's inverse pyramid; whenever he corrects an agent he asks how to make it a deterministic check rather than another AGENTS.md line. Source: https://www.youtube.com/watch?v=O_zcc6Xl12g
- **Ban nuance-prone APIs in product code (useEffect) and lint-enforce directory boundaries (Electron main versus renderer).** He says the class of problem is eliminated and never needs catching in review; conventional directories give agents context by structure. Source: https://www.youtube.com/watch?v=O_zcc6Xl12g
- **Ban nearly all comments (99%) and write lint rules whose errors tell the agent to fix the root cause.** Agents used comments and markdown to justify workarounds like timers and then spread them; comments go stale and are not enforceable. Source: https://www.youtube.com/watch?v=O_zcc6Xl12g
- **Keep the codebase pristine because agents copy the established pattern.** Workarounds and deprecated code spread like weeds; gardening is the job. Source: https://www.youtube.com/watch?v=O_zcc6Xl12g
- **Make verification the review surface: videos, screenshots, diagrams, formal checks.** Skills include a 'feature map' (site map of user-visible features for shared vocabulary), reusable custom CLIs for the driver, TLA+ model checking of notification flows, Lean proofs for a virtualization library, and Bombadil property-based UI tests; he reports bugs already found. Source: https://www.youtube.com/watch?v=O_zcc6Xl12g
- **Spend most token budget on verification.** Author says ~70% of a colleague's daily tokens go there too; testing everything is now economical. Source: https://www.youtube.com/watch?v=O_zcc6Xl12g
- **Run a post-release fuzz agent that uses the app like a user, opens fix PRs, and auto-merges.** Reported results for the team: 11,000 PRs in a month, 227 contributors, a stable release roughly daily, revert rate steady at about 0.5%, and performance improved. Source: https://www.youtube.com/watch?v=O_zcc6Xl12g
- **Add a state-chart skill that visualises state machines from the user's viewpoint for review alongside videos.** Author's own plugin skill. Source: https://www.youtube.com/watch?v=O_zcc6Xl12g
