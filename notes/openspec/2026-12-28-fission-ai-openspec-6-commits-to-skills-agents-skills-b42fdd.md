---
title: "Fission-AI/OpenSpec: 6 commits to skills/, .agents/skills/"
url: https://github.com/Fission-AI/OpenSpec/compare/b63cc4fb9a9c...a3a5b0425e04
source: openspec
kind: repo changes
published: 2026-12-28
words: 9114
tags: [skills, prompting, context, workflow]
signal: 4
read: full
---

OpenSpec cut its skills sharply (250 lines added, 721 removed): conditional steps moved into `references/`, and examples, restated guardrails and field lists were deleted. The diff is cut at 60,000 characters, so the sync, update and verify skills were not visible.

## Ideas

- **Move rare branches into reference files behind a one-line condition.** The project check in `openspec-apply-change/SKILL.md` carried the whole recovery logic; it now says that if `root` is `null` or an error has a `recovery` field, read `references/project-recovery.md` before anything else.
- **Delete output templates and guardrails that restate the steps.** Apply lost three sample output blocks and most of its guardrail list, keeping rules such as ticking a task only when fully implemented.
- **Do not list the fields of JSON the agent will read.** Apply and Propose dropped descriptions of `contextFiles`, progress, `template`, `rules` and the like, keeping the fields that need an action.
- **Let the CLI name the files instead of teaching the skill to find them.** Apply now ticks tasks in the files listed in `trackingFiles`, where it used to check and edit each task at a returned `sourcePath` and `line` and rerun after every one.
- **Verify progress once at the end from the tool.** Apply now reruns the instructions after the loop and reports that count and `state`, not its own tally.
- **After shortening a skill, check that its write safeguards survived.** A follow-up commit restored Explore's safeguards for creating a change; the text now requires a direct yes/no question on its own before any write, and says accepting recommendations is not consent.
- **Trim role-play and worked dialogues from a thinking skill.** `openspec-explore/SKILL.md` dropped its example conversations and "what you don't have to do" list and kept the stance, the consent rule and the commands.
