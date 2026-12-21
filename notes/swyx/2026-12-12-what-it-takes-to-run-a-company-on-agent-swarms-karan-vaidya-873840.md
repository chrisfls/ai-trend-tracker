---
title: "What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio"
url: https://www.youtube.com/watch?v=UexsaUJzmjg
source: swyx
kind: video
published: 2026-12-12
words: 3984
tags: [parallelism, security, sandbox, memory, cost]
signal: 3
read: full
---

Composio's CTO describes running security and SRE work as agent swarms with a common shape: a trigger, one agent per surface area, a judge, and a human who is paged or tagged. He adds scoped credentials and a firewall for untrusted text. It is a case study with little measured outcome, and part of it is a pitch for Composio Firewall.

## Ideas

- **Build each swarm as trigger, one agent per surface, judge, human.** Triggers are crons (every 30 minutes) or events (every deploy). One agent per surface area (Datadog logs, CloudTrail, CVE feeds) avoids split attention. Findings go to a tagged human. Composio's security swarm has a parent that scans advisories every three hours and child swarms that watch company logs every 30 minutes. ([swyx](https://www.youtube.com/watch?v=UexsaUJzmjg))
- **Page for suspicious findings and queue the rest for the morning.** Mild but notable activity goes into a queue published the next morning, so the human can sleep. The SRE swarm triggers on deploys, env var and config changes, since 70% of their incidents come from production changes, and suggests a rollback in the Slack thread 14 minutes after a deploy. ([swyx](https://www.youtube.com/watch?v=UexsaUJzmjg))
- **Add pattern-based agents beside surface-based ones.** A pattern agent covers attacks that span services, such as OAuth activity plus failed logins plus a usage shift in Datadog, which no single-surface agent sees. Deterministic checks are turned into code and the fuzzy rest stays with the LLM. ([swyx](https://www.youtube.com/watch?v=UexsaUJzmjg))
- **Give swarms minimal, scoped access, with no write access to production.** He says even smart swarms are prompt-injectable and probabilistic, and a wrong grant could take production down or breach customer data. ([swyx](https://www.youtube.com/watch?v=UexsaUJzmjg))
- ⚠️ **Screen untrusted text before it reaches the model, and screen outgoing actions.** The swarms read CVE feeds, advisories and GitHub issues, any of which can poison context, so Composio uses its own firewall, built on small language models trained on patterns from 1.5 billion tool executions last month. The claimed effectiveness is not shown. ([swyx](https://www.youtube.com/watch?v=UexsaUJzmjg))
- **Turn human feedback into memory and skills, and prune the swarm.** Tagged humans reply with corrections that update skills such as writing style. Their research agent added three to four agents a day, so they periodically merge near-duplicates. He rates the cost against hiring, not against token spend. ([swyx](https://www.youtube.com/watch?v=UexsaUJzmjg))
