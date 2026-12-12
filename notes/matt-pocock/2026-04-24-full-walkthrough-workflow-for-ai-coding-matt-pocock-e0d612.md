---
title: "Full Walkthrough: Workflow for AI Coding — Matt Pocock"
url: https://www.youtube.com/watch?v=-QFHIoCo-Ko
source: matt-pocock
kind: pinnacle video
published: 2026-04-24
words: 17258
tags: [workflow, context, planning, parallelism, sandbox, review]
signal: 5
read: full
---

Two-hour workshop walking one feature from client brief to AFK implementation: grill, PRD, vertical-slice Kanban, Ralph-style loop in Docker, then Sandcastle for parallel agents, with the author's reasoning on context limits and review.

## Ideas

- **Size every task to stay inside the smart zone, about 100K tokens, regardless of the advertised window.** Author says 1M windows just ship more dumb zone, good for retrieval not coding; show exact token count in a status line to know where you are. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
- **Prefer /clear to compact; make a fresh session the default state.** Keep the always-in-context system prompt tiny (he has seen 250K-token ones). Author dislikes compaction sediment and wants identical start state each time. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
- **Turn the PRD into a Kanban of vertical-slice (tracer-bullet) tickets with blocking edges and a HITL or AFK label.** Author catches the agent proposing horizontal slices (schema only) and corrects it; thin slices cross all layers so feedback arrives in slice one. A DAG also lets agents work in parallel, unlike numbered phases. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
- **Use a PRD as the destination document with an out-of-scope section, and do not read it.** Author argues that after a grill you only test the model's summarising; the out-of-scope list is where rejected decisions live. Delete the PRD after delivery (close the GitHub issue) to avoid doc rot steering later agents. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
- **Run an AFK Ralph loop as a script: cat all issue files into a variable, add the last 5 commits, pass a prompt with acceptEdits, run once first (once.sh) then loop in a Docker sandbox.** The prompt takes AFK issues only, prioritises bug fixes, infrastructure, tracer bullets, polish; emits a no-more-tasks marker. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
- **Parallelise with a planner, per-issue sandboxed implementers on worktree branches, a reviewer, then a merger agent.** Author's Sandcastle TypeScript library does this: planner reads the backlog and blocking graph, picks issues, each implementer runs in a Docker container on a branch, merger resolves type and test failures. Reports it as his flow for most projects for a while. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
- **Review in a cleared context so the reviewer is in the smart zone; push coding standards to the reviewer, let the implementer pull them as skills.** Author uses Sonnet to implement and Opus to review. ⚠️ Claims review in a fresh context catches many bugs. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
- **Make the human own planning and QA, automate implementation.** Manual QA is where taste is imposed; QA output becomes new tickets added to the board while agents implement. Author says automating idea, QA and research ends in slop. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
- **Prototype front-end ideas as three throwaway variants on a route and feed the winner back into grilling.** Author found browser/Playwright tools weak at judging UI in a mature codebase. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
- **Own your planning stack instead of adopting a framework (Spec Kit, OpenSpec, Taskmaster).** ⚠️ Author asserts that users who don't own the stack cannot fix it when it fails; he even dropped his 'concise, sacrifice grammar' rule once he stopped reading plans. Source: https://www.youtube.com/watch?v=-QFHIoCo-Ko
