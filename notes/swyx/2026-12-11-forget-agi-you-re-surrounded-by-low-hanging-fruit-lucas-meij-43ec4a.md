---
title: "Forget AGI. You're Surrounded by Low-Hanging Fruit — Lucas Meijer"
url: https://www.youtube.com/watch?v=-ZQHi-OiED0
source: swyx
kind: video
published: 2026-12-11
words: 8134
tags: [prompting, review, skills, workflow, parallelism, testing]
signal: 5
read: full
---

Meijer's rule is to solve only the problems you actually have, and to optimize for the operator's attention. He lists his daily patterns: a fixed cleanup prompt, diff stats split by code and tests, fresh-context review where each finding carries a proof, decision-first plans with a terse reply code, agents that set up their own evaluation, land commands, and narrated bug videos from an end-user-testing agent. Most evidence is one practitioner's daily use, with few numbers.

## Ideas

- **Fire one static cleanup prompt after every implementation task.** "Review your complete body of work, identify missed opportunities for simplicity and apply them, reuse code that makes sense to be shared, remove code that now's dead, find leftovers from previous attempts, and find shortcuts you took." He tweaks it per model but keeps it basically the same, and says it slows the codebase's drift into a mess. ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
- **Read the diff stat, split into production and test code.** His red flag is a plus/minus out of line with his intuition for the task, such as plus 800 in implementation code for a simple request, while plus 800 in tests may be fine. ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
- **Review in an empty context and require a proof for every finding.** A new agent with new context does the review, and each finding must come with a proof a user can hit: an integration test or a Playwright script. This stops the agent adding code for fictional edge cases ("if a bomb blows up in two availability zones, the modification date might be wrong"). He says it is slow, token-heavy and he hates it, and he has not found a review workflow he likes. ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
- **Have the plan skill state decisions, biggest first, and accept a terse reply code.** His `LPlan` skill, a variation on Matt Pocock's grill-me, turns each recommended answer into a statement, ordered so the big decisions come first, with rationale and alternatives in fold-outs. Replying "3B" means accept 1 and 2, reject 3 for alternative B, and assume 4-6 unread; the agent restates how it read the reply. He gave the skill a distinctive name so it is clear when the agent used it. ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
- **Make the agent prepare the evaluation.** The prompt tells it to think about the easiest way for him to judge the result. It opened the browser on the right lesson, and in the Pi settings change it launched the built agent and used `tmux send-keys` to reach the settings screen, so the animated rainbow was already on screen. ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
- **After a bad result, change the system, not just the prompt.** Options he lists: a line in AGENTS.md, better `--help` output, or restricting freedom. When agents kept making inconsistent UI (tooltips, padding, animations) he built a design catalog of every control and forced agents to use only those. He used the same reasoning to give cloud agents on Linux an iOS simulator on a remote Mac Mini, streamed to the browser, after the soft keyboard kept pushing buttons off place; that problem "completely went away". ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
- **Add a one-prompt land command.** "Commit and push your work, rebase when necessary. When successful delete this workspace." Once sent he can forget the task: either it lands on main or the workspace comes back with the problem. ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
- **Park ideas as forked workspaces that already have an agent working.** His Agents in the Cloud launch composer turns a noticed bug into a workspace with its own terminal, browser and agent, without changing focus, so the to-do list becomes computers that have taken a first stab. ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
- **Run an end-user-testing agent that may not read source and reports with narrated video.** It uses the product as a normal user and files findings as a narrated video, with karaoke-style subtitles at the top so they are not hidden by player UI, plus a ready prompt for the coding agent. The example video showed a plus button taking the quantity from 1 to 11. ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
- ⚠️ **Write up a skill after you have explained the same thing about three times.** At the fourth time he stops feeling good about himself, and the fix can be a code comment, an AGENTS.md change or a skill. He also urges reading other people's skills and adapting them rather than copying a library. He adds an unevaluated hunch that running the interview and not reading it still beats skipping it. ([swyx](https://www.youtube.com/watch?v=-ZQHi-OiED0))
