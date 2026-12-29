---
title: "Fission-AI/OpenSpec: 3 commits to skills/, .agents/skills/"
url: https://github.com/Fission-AI/OpenSpec/compare/a3a5b0425e04...59501036257b
source: openspec
kind: repo changes
published: 2026-12-29
words: 9044
tags: [skills, prompting, context, workflow]
signal: 3
read: full
---

OpenSpec shortened its Archive, Bulk archive and Verify skills (the three `SKILL.md` files gain 75 lines and lose 401) by moving rare branches into `references/` files read on a stated condition and deleting templates, examples and repeated rules. The commits give no measured effect, and the cached diff is cut partway through the Verify skill.

## Ideas

- **Move rare branches into reference files behind an explicit trigger.** The roughly 13-line "Project check" recovery tree became one paragraph: continue if `root` is an object; if it is `null` or an error has a `recovery` field, read `references/project-recovery.md` before running anything else.
- **Load handling for optional fields only when the field is present.** The long rules for `context` and `operationGuidance` became "If the response includes `context` or `operationGuidance`, read `references/context-and-guidance.md`", in both archive skills.
- **Keep the common case inline and send only the exceptions to a reference.** In `openspec-archive-change`, the five-branch missing-main-spec rules now load from `references/missing-main-spec.md` only for MODIFIED or RENAMED requirements or no ADDED ones; the plain new-spec case stays in the skill.
- **Delete guardrail lists that restate the steps.** Both archive skills cut their closing "Guardrails" bullets down to the inline-merge safeguard and the lifecycle-actions rule.
- **Drop output templates and worked examples from a skill.** The "Output On Success" blocks and, in bulk archive, the two conflict-resolution examples and partial and empty-result templates shown in the diff were removed.
- **State a flag rule once instead of listing every command.** Store selection listed 11 commands and an example; it now says to add `--store <id>` to every command that reads or writes specs or changes, references included, and later "with the same selected-root flags" repeats are gone.
- **Cut rationale and tool behaviour the agent need not act on.** Removed lines include that the CLI counts only `x` checkboxes, and why a batch past midnight must not recompute the archive name; the instructions themselves stay.
- **Say that a confirmation is required even when the request seems to answer it.** `openspec-bulk-archive-change` step 7 now reads "wait for the answer, even if the request already named the changes".
