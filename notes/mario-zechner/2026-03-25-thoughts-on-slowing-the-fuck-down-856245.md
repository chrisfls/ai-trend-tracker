---
title: "Thoughts on slowing the fuck down"
url: https://mariozechner.at/posts/2026-03-25-thoughts-on-slowing-the-fuck-down/
source: mario-zechner
kind: pinnacle post
published: 2026-03-25
words: 2439
tags: [workflow, review, planning, evals, context]
signal: 4
read: full
---

Argues that unattended agent swarms compound small errors with no human bottleneck, that agentic search has low recall on large codebases, and that people should limit generated code and hand-write architecture.

## Ideas

- **Cap how much code agents generate per day to your actual review capacity.** The reasoning: a human is a bottleneck whose pain triggers cleanup, while an agent army removes both, so small errors compound unseen. ⚠️ Anecdotal evidence only; he cites reports of teams having "coded themselves into a corner" and has not found peers for whom swarms work.
- **Delegate only tasks that are scoped, have a closed evaluation loop, and are not mission critical; stay the final quality gate.** Auto-research on startup time works because of an evaluation function, but that function ignores code quality, complexity and even correctness if it is weak.
- **Write what defines the system's gestalt (architecture, API) by hand or pair with the agent.** Friction builds understanding and fixes the recall problem because you can steer the agent to the right code.
- **Expect low recall from agentic search as the codebase grows: the agent misses existing code, duplicates and creates inconsistencies.** Holds regardless of ripgrep, LSP or vector index per his view; not measured here.
- **Do not trust agent-written tests as the measure of correctness in a codebase you no longer understand.** Manual testing of the product becomes the only reliable check; ⚠️ asserted.
- **Memory systems and AGENTS.md only fix error categories you actually observed.** Agents will repeat errors and invent new ones.

Sources: https://mariozechner.at/posts/2026-03-25-thoughts-on-slowing-the-fuck-down/
