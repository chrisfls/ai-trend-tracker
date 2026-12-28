---
title: "EveryInc/compound-engineering-plugin: 51 commits to skills/, .agents/skills/, docs/solutions/skill-design/"
url: https://github.com/EveryInc/compound-engineering-plugin/compare/0f34f50bb635...968d5ad445a5
source: compound-engineering
kind: repo changes
published: 2026-12-28
words: 10506
tags: [skills, evals, prompting, models, subagents, workflow]
signal: 4
read: full
---

The project dropped its rule of resolving model conflicts in favour of one vendor (Sol) and now settles them by running skills on every supported model, with a written procedure for model releases that uses evals to retire stale lines. It also removed three skills; the diff is cut at 60,000 characters, so most reference and script changes were not visible.

## Ideas

- **Settle conflicting vendor guidance by running it, not by vendor rank.** `ce-skill-work/SKILL.md` said "Sol-first portability"; it now says a line earns its place by changing behaviour on at least one supported model, model-specific settings go where the model is chosen, and remaining conflicts are run on every supported model.
- **Keep a table of frontier and floor models per family, and change skills only when an entry changes.** The new `references/model-turnover.md` tunes on the frontier, requires skills to hold on the floor, says a release date alone changes nothing, and bars adding a model's name or branch to a skill.
- **Retire a fix when the old skill passes its eval on the new floor model.** Run the scenario's `pre` arm (the skill before the fix); a pass is only a candidate until three more runs pass on every family's floor, then remove the lines and keep the scenario to guard the behaviour.
- **Blame a new model only for failures the previous one does not have.** The same procedure reruns each failing scenario on the previous model the same day, and reads the failing answer to separate a skill finding from a grader finding.
- **Pin the models in eval runs and name them in results.** `references/evaluate.md` added `--tier floor|frontier` and `--model`, because host defaults change without notice.
- **When an exclusion has no effect, look for a competing verdict elsewhere in the file.** `edit-skill.md` added that another block ruling on the same case can override it; remove the verdict from every block that does not own it.
- **Send context-filling steps to a read-only subagent and keep only its answer.** `ce-work/SKILL.md` added this for wide searches, long logs and debugging hunts, while small steps and the code a change needs stay in the main session.
- **Point to a harness's own instructions instead of carrying a second driver reference.** `ce-test-browser/SKILL.md` removed its closing "Driver Reference" section, and its route reference is now described as how to map files to routes instead of a set of route patterns; the commit says copied commands and a route table were replaced with their rules.
- **Cut skills that only forward or wrap, once the alias has served.** The diff deletes the deprecated `ce-compound-refresh` alias, plus `ce-promote` and `ce-test-xcode`, and drops the pointer to `ce-promote` from another skill's description.
- **Let an explanation skill draw a table or text diagram only where structure is the difficulty.** `wtf/SKILL.md` added this for branching, handoffs and comparisons, with only the links the source states and no Mermaid, since the reader may be in a terminal.
