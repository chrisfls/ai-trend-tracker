---
title: "garrytan/gstack: 6 commits to *SKILL.md.tmpl"
url: https://github.com/garrytan/gstack/compare/126c6751e644...a101be7f5448
source: garry-tan
kind: repo changes
published: 2026-12-29
words: 4208
tags: [skills, prompting, workflow, harness, review]
signal: 4
read: full
---

gstack rewrote `/document-release` from a long gated audit into a short commit-by-commit procedure that states the failure it prevents, and trimmed other skills. Smaller changes move a tool step into a script flag, state a safety hook's blind spots and close a gap in the post-ship live check.

## Ideas

- **Audit docs commit by commit, with a written ledger filled before any edit.** `document-release/SKILL.md.tmpl` now has the agent give every commit a line in a scratch file (`before -> now | words the docs use | docs that say the old thing`), then recheck every line at the end. The skill's reason: a docs pass usually fails by reading commit titles, fixing the big features and never opening the small commits.
- **Replace taxonomy and gate lists in a skill with the failure to avoid and a short procedure.** The same file lost the Diataxis coverage map, the "Only stop for / Never stop for / NEVER do" lists, the spawned-session rules and the version-bump question, leaving four steps (list, find, correct, finish) and a short "leave alone" list.
- **List the stale sentences a diff search will miss.** `document-release` now names counts and lists, "only", "always" and "currently", defaults and limits, broken examples and duplicate pages, and says to open a feature's own page even when the search finds nothing in it.
- **Judge "no user-visible change" from the files, not the commit title.** `document-release` allows "nothing a reader would notice" only for tests, CI, dependencies and pure refactors.
- **Move a multi-call tool step out of skill prose into one script flag.** `plan-tune/SKILL.md.tmpl` had pseudo-code telling the agent to call three `mcp__gbrain__*` tools and then pass `--gbrain-published true|false`; it now runs `gstack-distill-apply --to-brain`, which prints `BRAIN: saved <slug>` or why not, and says not to save it another way.
- **State what a guard hook cannot see, and leave those cases to the agent.** `careful/SKILL.md.tmpl` added that the hook misses deletes inside scripts, computed paths, overwrites and branches moved in another repository ("there, only you ask"), and that a plain `rm` inside the session folder never asks.
- **Run the live check when the change is already live.** `ship/SKILL.md.tmpl` stopped on the base branch; it now does the step 6 live check first, and skips the ten-minute wait only if the change has been live that long, among other listed cases.
- **Cut cross-skill coupling when the caller no longer uses it.** `document-generate/SKILL.md.tmpl` dropped its "called from /document-release" mode from the description, the intro and the scoping step.
