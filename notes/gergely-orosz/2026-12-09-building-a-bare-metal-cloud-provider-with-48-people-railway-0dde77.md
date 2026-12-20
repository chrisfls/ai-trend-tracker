---
title: "Building a bare-metal cloud provider with 48 people: Railway"
url: https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider
source: gergely-orosz
kind: post
published: 2026-12-09
words: 2026
tags: [testing, security, workflow, models]
signal: 3
read: full
---

Show notes for a podcast with Railway's CEO, whose team of under 50 runs its own bare-metal cloud. The agent-relevant parts are Rust as a compile-time check for agents, formal verification and heavy testing, and self-attacking with models after a breach. The page is a summary of the talk and includes sponsor segments.

## Ideas

- **Choose a language whose compiler checks more of what the agent writes.** Jake Cooper says that starting today they would use Rust, and expects to remove all Go next year, because Rust flags more error types at compile time and fits the "agent validation loop". [post](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)
- **Pair agent-built infrastructure with formal and simulation tools.** Railway uses Stateright (a model checker), TLA+ and Antithesis, and built a distributed filesystem in Rust (NVMe write, peer quorum, then copy to NAS) using agents and formal verification. ⚠️ Described in an interview, with no failure data. [post](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)
- **Write far more tests, since agents make them cheap.** "You should be writing an almost infinite number of tests. They're basically free now." The CEO also expects system lifespans of 6 to 9 months at hypergrowth firms, down from 18. ⚠️ Asserted. [post](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)
- **Attack yourself continuously with models, after a breach.** After the October incident Railway runs abliterated models against its own codebase before attackers do, removes unnecessary risky access, and discloses publicly. ⚠️ Described, with no results. [post](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)
- **Make the product legible to agents.** A Stack Overflow-style public support forum with hundreds of thousands of documents is credited with agents recommending the platform, and the CEO says 70% of users are now agents, up from 5% in January. ⚠️ Asserted figures. [post](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)
