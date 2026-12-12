---
title: "Amp at Honeycomb"
url: https://ampcode.com/notes/amp-at-honeycomb
source: thorsten-ball
kind: post
published: 2026-12-10
words: 1700
tags: [workflow, review, sandbox, models, planning]
signal: 4
read: full
---

Engineering-leader case study of rolling out a cloud coding agent at an observability company: remote environments, optional human review with danger zones, and hunting the next bottleneck.

## Ideas

- **Give agents remote, per-task environments so several can run at once and verify changes without waiting on deployed previews.** A July survey found engineers running several agents on laptops that could not keep up and testing only in per-PR preview deployments; remote sandboxes removed the push-and-wait loop. Source: [Amp at Honeycomb](https://ampcode.com/notes/amp-at-honeycomb)
- **Get the main monorepo to boot in the agent sandbox so the agent can start the app and check its own work, then stop supporting local development in most cases.** Rationale: two environments means neither gets good, and one setup fix merged by the enablement team reaches everyone at once; local use stays allowed, owner debugs it. Source: [Amp at Honeycomb](https://ampcode.com/notes/amp-at-honeycomb)
- **Link every PR to the agent thread that produced it, and share threads (multiplayer) in team chat so a change arrives with its conversation.** By October, 220 of 240 PRs merged to the internal automation repo linked a thread. Source: [Amp at Honeycomb](https://ampcode.com/notes/amp-at-honeycomb)
- **Make human code review optional per change, with the author deciding, and designate danger zones that are never auto-approved, such as storage internals and database migrations.** Q3 project of the enablement team; no incident data reported. ⚠️ Policy, outcome not given. Source: [Amp at Honeycomb](https://ampcode.com/notes/amp-at-honeycomb)
- **Roll the agent tool out in rings (enablement team, friends and family, all of R&D) so each ring finds problems and the support people have hit the answers themselves.** Over 100 users by early November; added a staffed support chat channel, weekly tips-and-losses session, and a written AI expectations document. Source: [Amp at Honeycomb](https://ampcode.com/notes/amp-at-honeycomb)
- **Keep model choice outside the dev tool so a vendor's sudden price terms do not force a tool switch.** Their model vendor asked them to spend 5x or more overnight; the agent platform lets them offer several models. Source: [Amp at Honeycomb](https://ampcode.com/notes/amp-at-honeycomb)
- **Find the next bottleneck with a one-minute weekly "what slowed you down" question, plus wait times: PR before first look, between review rounds, merged-to-deployed.** Author's frame is Theory of Constraints: writing code, then review, now capacity to absorb change; code review was the top cited bottleneck across seven teams. Source: [Amp at Honeycomb](https://ampcode.com/notes/amp-at-honeycomb)
- ⚠️ **Expect no tidy KPI for agent spend; the author claims throughput doubled and predicts 2-4x more PRs in six months.** Asserted, cannot separate tool effect from process work. Source: [Amp at Honeycomb](https://ampcode.com/notes/amp-at-honeycomb)
