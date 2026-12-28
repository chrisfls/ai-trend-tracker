---
title: "Attention Surfaces, Not Decision Inboxes: Agentic UX Beyond Chat"
url: https://hugobowne.substack.com/p/attention-surfaces-not-decision-inboxes
source: hugo-bowne-anderson
kind: post
published: 2026-12-24
words: 1312
tags: [ux, prompting, planning, security, workflow]
signal: 3
read: full
---

The post is a long prompt that has an agent research the user, interview them, then build a personal surface where agents and apps send items that need attention. It reports no results from running it.

## Ideas

- **⚠️ Give agents one owned place for updates and approvals, outside any chat thread or vendor.** The prompt sorts events into interrupt now, wait, or roll into a digest, and lets items be handed back to an agent.
- **⚠️ Have the agent scan read-only and report before it asks anything.** It summarizes what it found in 5 to 8 bullets and invites corrections, without showing secrets or crawling the home directory.
- **⚠️ Interview in rounds of 2 to 4 structured questions, each with a recommended default.** Skip what is settled and offer early to let the agent make the technical choices.
- **⚠️ Make agent writes idempotent, with deduplication keys and in-place status updates.** Retries and job state changes then never create duplicates.
- **⚠️ Treat stored item content as untrusted when agents read it back.** Render it safely and keep agent credentials separate from human access.
- **⚠️ Keep feedback on presentation in a plain file every writing agent reads.** Requests such as "show me this less often" then apply to all of them.
- **⚠️ End the build by sending a real item through the live API or CLI.** Passing tests is not enough to prove the loop works.
