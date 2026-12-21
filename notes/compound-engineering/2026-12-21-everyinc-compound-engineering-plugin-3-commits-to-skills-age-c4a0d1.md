---
title: "EveryInc/compound-engineering-plugin: 3 commits to skills/, .agents/skills/, docs/solutions/skill-design/"
url: https://github.com/EveryInc/compound-engineering-plugin/compare/2797c4f322fd...0f34f50bb635
source: compound-engineering
kind: repo changes
published: 2026-12-21
words: 7293
tags: [skills, harness, workflow]
signal: 3
read: full
---

All three commits are Windows Git Bash fixes, rolled out across about 25 skill reference files. Skills that create temp or scratch directories now convert the path before handing it to the agent's file tools or to subagents. The same change adds a rule for this to the authoring standards, and `ce-retro` gets a script-side fix for choosing the right `bash`.

## Ideas

- **Convert a temp path with `cygpath -m` once it leaves Bash as text.** Before, skills such as `ce-bakeoff`, `ce-brainstorm`, `ce-code-review`, `ce-plan`, `ce-dogfood` and `ce-babysit-pr` used the raw `SCRATCH_ROOT` or `mktemp -d` path. After, each adds `if command -v cygpath >/dev/null 2>&1; then SCRATCH_ROOT="$(cygpath -m "$SCRATCH_ROOT")"; fi` right after the root is chosen. The stated reason is that Git Bash rewrites `/tmp` only for arguments to native programs, so native tools that get the path as text resolve it to `<current drive>:\tmp` (#2180). ([compound-engineering](https://github.com/EveryInc/compound-engineering-plugin/compare/2797c4f322fd...0f34f50bb635))
- **Record a portability rule in the authoring standard, with its reason.** `skills/CODING_STANDARDS.md` gains a bullet, and the "Temp directories" section of `docs/solutions/skill-design/portable-agent-skill-authoring.md` gains a sentence, covering paths "printed for the agent's file tools, or written into a subagent brief or a prompt file". Reviewers and skill authors get the rule and the issue number instead of rediscovering the failure per skill. ([compound-engineering](https://github.com/EveryInc/compound-engineering-plugin/compare/2797c4f322fd...0f34f50bb635))
- **Move environment-specific shell choice from prose into the script.** In `skills/ce-retro/scripts/retro-state.py`, `cmd_sessions` used a bare `"bash"`. On Windows that runs the WSL launcher from System32, which cannot see the host's session stores. A new `windows_bash()` takes `CE_PEER_BASH`, then `CLAUDE_CODE_GIT_BASH_PATH`, then a standard Git for Windows install, then any `bash` on PATH, and never System32 or Sysnative. If none is found it fails with an "install Git for Windows or set CLAUDE_CODE_GIT_BASH_PATH" message. ([compound-engineering](https://github.com/EveryInc/compound-engineering-plugin/compare/2797c4f322fd...0f34f50bb635))
