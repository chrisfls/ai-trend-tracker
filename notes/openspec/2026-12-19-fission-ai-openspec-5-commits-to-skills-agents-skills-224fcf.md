---
title: "Fission-AI/OpenSpec: 5 commits to skills/, .agents/skills/"
url: https://github.com/Fission-AI/OpenSpec/compare/7413e4142d8e...b63cc4fb9a9c
source: openspec
kind: repo changes
published: 2026-12-19
words: 8556
tags: [skills, workflow, prompting, harness, context]
signal: 3
read: full
---

OpenSpec rewrote the "project check" block that is repeated in all its workflow skills, so the CLI's JSON errors tell the agent how to recover. It also slimmed its router skill and added a reference on how agents should write `openspec/config.yaml`. Commit titles are the only rationale given.

## Ideas

- **Let the CLI's JSON errors carry the recovery step and keep the skill text short.** In 13 `SKILL.md` files the "Project check" paragraph went from explaining that `"root": null` means not set up and that a non-zero exit is an answer, to "Read the JSON even if the command exits non-zero". A new line says that for an error with `recovery: agent`, the agent follows its `fix`, tells the user and retries, and for `recovery: user` it stops and shows the error and fix.
- **Check a null root before deciding the project isn't set up.** The skills now say `"root": null` may be hiding a declared store that can't be resolved. In that case, when a `status` error begins `Declared in` or `Invalid store declaration in`, the agent stops before writing and shows the user the error's `message` and `fix`. Commands like `openspec new change` can create a root as a side effect.
- **Branch the router on how it was reached.** `skills/openspec/SKILL.md` dropped its closing "If this project does not use OpenSpec" paragraph for two cases when there is no root. If the agent auto-selected the skill, it answers normally and mentions no setup. If the user named OpenSpec, it asks whether to run `openspec init`, use a store, or continue without. In both cases it never creates the root as a side effect.
- **Cut the router's role text and send it to references by task.** The opening "You are the starting point... do one of three things" became "Use the reference or workflow skill that matches the request", followed by a list mapping status, config editing, and help or troubleshooting to `references/where-things-stand.md`, `project-config.md` and `answers.md`.
- **Tune the router's description so a config edit always loads the reference.** Its frontmatter description gained "Use for any edit to openspec/config.yaml, even a single rule", so the config-writing guidance in the new `references/project-config.md` is reached.
- **Keep readable-from-code facts out of the project config.** The new `project-config.md` says to save guidance only when the user explicitly asks for a lasting rule, and that a clear request needs no further approval. Before, `answers.md` said to edit the file only after the user approved the wording. It says to include only constraints that change how agents write artifacts or run a workflow, and to leave out project documentation and facts agents can read from the code, such as the tech stack. The explore skill's description of `context` changed from "project background - tech stack, conventions, constraints" to "project-wide constraints and guidance for OpenSpec workflows".
