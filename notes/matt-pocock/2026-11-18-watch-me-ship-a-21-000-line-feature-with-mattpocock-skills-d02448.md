---
title: "Watch me ship a 21,000-line feature with mattpocock/skills"
url: https://www.youtube.com/watch?v=jVBlkOF8sHk
source: matt-pocock
kind: video
published: 2026-11-18
words: 14661
tags: [workflow, planning, review, parallelism, skills]
signal: 5
read: full
---

Screen-recorded end-to-end build of a ~21,000-line thumbnail editor feature using grilling, prototypes, spec and tickets, AFK implement-spec, a stacked PR review, and a retro that turns review comments into lint rules.

## Ideas

- **Pick the entry skill by expected diff size: one-shot small diffs, grill-with-docs for big ones, bail out to a multi-session planner (wayfinder) if it grows.** Then run grill, prototype, spec plus tickets, compact, implement-spec AFK. Author reports the full run produced a 21,000-line PR with about 30 agent sessions; prompt with the why rather than the what. Source: https://www.youtube.com/watch?v=jVBlkOF8sHk
- **Grill against a glossary and ADRs, and scenario-test candidate names in a table of sentences.** Author renames concepts during grilling (thumbnail diagram versus scene), checks ADRs as Chesterton's fences, and says the language becomes the data model; agent suggested an ADR without asking, which he dislikes. Source: https://www.youtube.com/watch?v=jVBlkOF8sHk
- **Prototype several variants, pick one, then freeze the decision space before AFK implementation.** Author uses three UI variants, rejects two, iterates; he says he gives the implementer few decisions because more nuance means worse choices. Source: https://www.youtube.com/watch?v=jVBlkOF8sHk
- **Split a huge PR into stacked PRs that are two-way doors ending in one one-way door, behind a feature flag, and review only the one-way (migration) PR carefully.** Agent produced 7 PRs; a first merged glossary/ADR PR with auto-merge; the rest merged in order by a background subagent. Source: https://www.youtube.com/watch?v=jVBlkOF8sHk
- **Turn review comments and session transcripts into ratcheted deterministic checks via a retro skill.** Retro read ~30 transcripts plus 12 review comments, found no written standard covered them, and proposed lint rules (ban `as`, `useEffect`, raw fetch, `useSearchParams`) with ~2,000 and ~230 existing violations to ratchet, plus issues against his own skills. Source: https://www.youtube.com/watch?v=jVBlkOF8sHk
- **Audit comments as workaround fig leaves and ban them in trial folders.** In the new feature 18% of lines were comments versus 12% repo-wide; an aggressive audit found 22 deletable, 18 workarounds to fix, and 3 ADR candidates. ⚠️ Author's hypothesis is that comments let agents justify workarounds. Source: https://www.youtube.com/watch?v=jVBlkOF8sHk
