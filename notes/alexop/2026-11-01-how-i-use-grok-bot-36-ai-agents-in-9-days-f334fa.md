---
title: "How I Use Grok Bot: 36 AI Agents in 9 Days"
url: https://alexop.dev/posts/how-i-use-grok-bot/
source: alexop
kind: post
published: 2026-11-01
words: 3545
tags: [workflow, memory, security, subagents, planning]
signal: 3
read: full
---

Nine-day account of running a fleet of 36 cloud bots from a Slack-like app: one routing bot, one bot-builder, specialists per job, and guardrails. Product-specific, but the organisation rules transfer to an agent stack.

## Ideas

- **Route everything through one front-door agent that never does work itself, and turn every unmet need into a new specialist.** He gave the rule "never do anything yourself, only delegate"; the builder bot first checks for an existing bot, asks one to three multiple-choice questions, then writes a persona with one job and explicit anti-jobs. It created about 26 of 36 bots. Downside he reports: the router text went stale after two bots were deleted.
- **Put facts in memory, exact lists in files, and human-visible data in an external database; share files, not chats.** A bot that keeps its plan in chat memory can lose track; one that reads `plan.md` every time does not. Over 30 days 77 percent of usage was him chatting, 15 percent routines and 8 percent bot-to-bot.
- **Write anti-jobs and guardrails into every persona (drafts only, explicit yes for delete/buy, nothing invented, logins in a vault) and treat them as a second layer behind real approvals.** He notes persona rules live in memory and docs say safety belongs in approvals.
- **Keep routines quiet by default.** 36 bots each saying "nothing new" would be unbearable.
- **Ask the agent to turn an explained task into a skill, and to store skills in a private repo.** Plus a bot that reads fleet chats each weekday for friction and suggests automations biweekly.
- **Shrink the repo before cloud coding agents work on it.** A bot cut checked-in images from 257.8 MB to 14.2 MB (-94.5 percent) and added a CI check; merge still needed his OK.

Sources: https://alexop.dev/posts/how-i-use-grok-bot/
