---
title: "I'm just a meat proxy"
url: https://justin.searls.co/posts/im-just-a-meat-proxy/
source: justin-searls
kind: pinnacle post
published: 2026-11-12
words: 7606
tags: [workflow, harness, review, parallelism, evals, security]
signal: 5
read: full
---

Searls describes a closed loop in which in-app bug reports become GitHub issues, fresh agents fix them overnight, and only decisions that need a human reach an inbox app on his phone. His agents ship 20 to 40 issues a day across about a dozen iOS apps. Most of the post is a spec for the loop, with gotchas he hit.

## Ideas

- **File bugs from inside the app with a rolling recording, logs and a deep link.** His `darn_it` Swift package attaches the last minute of screen and microphone audio, turned into a timestamped contact sheet and a transcript to save tokens, plus build identity, console logs and network activity. A typed route URL jumps the agent to the app state. The spec adds a JSON event timeline with a small query tool so agents never paste it into context. Reports are filed as GitHub issues.
- **Make code decide and models work.** Scheduling, eligibility, claims, retries, counting and every gate that spends tokens are plain scripts, and a model's job starts inside one issue. The runner skips paused, ineligible and over-budget cases with exit 0 and a reason in the log, and supports `--dry-run`. Eligible means open, allowlisted repo, trusted author, no `human`/`backburner`/`skip-triage` label and no open PR.
- **Give each issue a fresh agent in its own worktree, and make it reproduce before it fixes.** Bugs get reproduced first with before and after recordings, features get built, reviewed, merged and shipped to TestFlight, spikes return findings, and design questions get two or three interactive SwiftUI prototypes. Evidence matches the failure: video for interactions, screenshots for layout, failing-then-passing tests for logic.
- **Review in a fresh session, ideally on another model, in at most 3 rounds.** The spec says never self-review, only blocking findings earn another round, and a finding is reproduced before it is fixed. It suggests the strongest model implements and a cheaper one reviews.
- **Route every human-only decision to one inbox and keep each card answerable in under a minute.** Agents label stuck issues `human` (6 to 10 a day) and publish a card with the one question, the evidence and a recommendation. The answer is posted as a comment and the label removed, and that readmits the issue. Two unfinished attempts also label it `human`. He advises routing every human step to one place and then shrinking it.
- **Watch workers with a zero-model watchdog.** It kills, by exact PID and process tree, any worker with no log writes and almost no CPU for about 25 minutes, or past a hard cap, and returns the issue to the queue with its checkpoint. The spec says never to use `pkill -f` because prompts in argv will kill sibling workers.
- **Run a daily retro agent on a script-built evidence packet.** A script collects the last 24 hours of opened, closed and reopened issues, verdicts and stalls, and fails if a source can't be read. A fresh agent writes the retro with at most three plans, each naming the metric it moves. Taste-rule proposals need explicit approval. One retro found and repaired a watchdog after a MacBook sat idle most of a day.
- **Turn repeated corrections into a durable ledger the reviewers enforce.** After he filed repeated issues about SwiftUI sheets with custom text labels in place of system dismiss/confirm icons, MeatProxy asked whether to enforce it, and he approved a rule every later reviewer checks.
- **Treat everyone but a named trusted author as data.** Headless unattended agents need bypassed permissions or an allowlist written in advance. The spec pairs bypass with a trusted-author rule, a scoped bot account and a Mac that holds no production credentials. Issues from others get labelled `human` by script and never reach a model.
- **Prove the setup from a scheduled job and keep always-on real devices.** A throwaway LaunchAgent must show login, `gh`, build and upload working unattended, since launchd's environment differs from Terminal. A zero-model probe re-checks logins daily. An always-on iPhone and iPad mini wired to the Macs for WebDriverAgent were, he says, "the biggest unlock".
