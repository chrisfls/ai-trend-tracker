---
title: "mattpocock/skills: 28 commits to the repository"
url: https://github.com/mattpocock/skills/compare/f72828b19631...6634aff3416b
source: matt-pocock
kind: repo changes
published: 2026-12-19
words: 8842
tags: [skills, subagents, review, testing, prompting, workflow]
signal: 4
read: full
---

Pocock's skills repo made many small fixes to skill wording, each with a changeset that names the problem a user reported. The most useful changes remove a word cap that silently dropped review findings, make grilling and wayfinder sessions stricter about facts and decisions, and add checks against invented citations and drifting mocks. The diff was cut at 60,000 of 69,869 characters, so the tail (docs and scripts) was not fully seen.

## Ideas

- **Drop the word cap from review sub-agent briefs.** In `engineering/code-review/SKILL.md` the Standards and Spec sub-agent briefs ended with "Under 400 words". The changeset says the cap "silently dropped findings on large diffs", so it was removed from both. This follows issue #1594.
- **Define "done" for grilling as every fact looked up.** In `productivity/grilling/SKILL.md` the line "every branch of the design tree visited, nothing left silently assumed" gained "every fact looked up". The changeset says an agent could finish by parking unchecked facts in a "not verified" list. The skill already tells the agent to send a fresh-context sub-agent to find facts and never to ask the user for what it can look up.
- **Make a research ticket always block the grilling ticket that discusses it.** `engineering/wayfinder/SKILL.md` adds "It always blocks a grilling ticket where the findings are discussed". The changeset says this stops a finding being recorded as a decision the user didn't make.
- **Keep a wayfinder map open until its fog list is empty.** In the choose-a-ticket step, when no frontier tickets remain, the agent now asks the user how to turn "Not yet specified" into tickets. Before, it took the first frontier ticket and said nothing about the fog. Resolved decisions go under the `## Decisions so far` heading, not appended to the map's end, where they had landed under "Out of scope".
- **Give a nested review a fixed point.** `engineering/implement/SKILL.md` changed "call the Skill tool with 'code-review' to review the work" to "...to review all commits made in this session". The changeset says code-review otherwise stops to ask which range to review.
- **Only cite URLs opened this session.** `productivity/teach/SKILL.md` gained "Only cite URLs you have opened this session". The changeset says lessons were linking dead pages and invented anchors.
- **Name mock drift as a third test anti-pattern.** `engineering/tdd/SKILL.md` adds it beside implementation-coupled and tautological tests. A boundary mock returns something the real dependency never would, so the test passes against behaviour that doesn't exist. The fix is to take the mock's behaviour from an independent source, such as a recorded response, the dependency's docs or types, or a contract test.
- **Refer to a skill by name and not as a slash command.** `improve-codebase-architecture` changed `/codebase-design` to "the `codebase-design` skill" in its SKILL.md and HTML-REPORT.md. The changeset says harnesses without slash commands can't follow the old form.
- **Delete a skill whose last step does too much.** `misc/setup-pre-commit` was removed, since its final step staged and committed every changed file, sweeping unrelated work in progress into the commit. The orphaned `teach/GLOSSARY-FORMAT.md`, which nothing linked, was also deleted.
- **Reword text that security scanners read as prompt injection.** In `setup-matt-pocock-skills` the phrase "and don't raise it" was dropped from the PR-request-surface line. Behaviour is unchanged, and the wording no longer trips Snyk's prompt-injection check on skills.sh. The same skill no longer tells the agent to edit through a symlinked `CLAUDE.md`, since that could change a file outside the repo.
