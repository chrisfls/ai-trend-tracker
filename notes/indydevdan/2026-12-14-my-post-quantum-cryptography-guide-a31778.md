---
title: "My Post Quantum Cryptography Guide"
url: https://www.youtube.com/watch?v=rOdwPZjrRAQ
source: indydevdan
kind: video
published: 2026-12-14
words: 6555
tags: [skills, security, sandbox, workflow, hype]
signal: 3
read: full
---

IndyDevDan runs a free `/pq-migrate` skill that sweeps a machine for classical key exchange (RSA, elliptic curve) and gives a scorecard. He then shows a "Tiny Software Factory" with read-only, approve and agentic modes, which he promotes as a paid product. The premise that frontier labs broke classical cryptography is asserted, and the host says it is outside the channel's wheelhouse; the other guests on the 12-10 podcast read the same rumor as unconfirmed.

## Ideas

- **Gate a skill's scope with an interview, then sweep read-only.** `/pq-migrate` uses AskUserQuestion to ask what to cover (one technology, a full sweep, machine, repo, named hosts or cloud accounts), then Claude Code fires sub-agents in fork mode. The result is a scorecard: 11 classical items to update, 3 he can't change, 6 already migrated, as markdown and HTML reports. ([indydevdan](https://www.youtube.com/watch?v=rOdwPZjrRAQ))
- **Run the same read-only audit on two models and compare.** He ran the skill in Claude Code on Opus 5.5 and in the Pi agent on a local DeepSeek V4 flash. Both found things, and he says a state-of-the-art model finds every classical algorithm while the workhorse model gave "really great results". Both reports came back, with the HTML half-written by DeepSeek. ([indydevdan](https://www.youtube.com/watch?v=rOdwPZjrRAQ))
- **Gate tool calls with a local read-only classifier.** In Pi he enabled a classifier he built on a local 4-bit model: `ls` was classified safe at 96% confidence, and it blocked the DeepSeek agent's write of an HTML file. This is shown on a few calls only. ([indydevdan](https://www.youtube.com/watch?v=rOdwPZjrRAQ))
- **Give a durable agent three autonomy modes with a proof command.** The factory UI has read-only, approve and agentic modes. For an OpenSSH upgrade, the agent made a backup, asked approval for the command, showed the diff, then ran a proof command against GitHub that printed the hybrid ML-KEM + X25519 exchange. Everything is logged with history and diff, and cron prompts (audit tools, research technology, agentic secure) run it unattended. ([indydevdan](https://www.youtube.com/watch?v=rOdwPZjrRAQ))
- **Vet third-party skills before running them.** He tells viewers to have their own agent read his skill first, since any random skill could prompt-inject them. ([indydevdan](https://www.youtube.com/watch?v=rOdwPZjrRAQ))
