---
title: "My New Favorite Skill Is Effortless"
url: https://www.youtube.com/watch?v=oOSVfJ3PUIs
source: theo
kind: video
published: 2026-12-17
words: 4717
tags: [skills, workflow, context, harness, prompting]
signal: 4
read: full
---

Theo walks through his `catch up` skill: sent to a stale thread, it checks live GitHub and the default branch, then either drops the work (closes the PR, cleans up, settles the thread) or rebases and gives a short four-part summary. He says it clears more than half the threads he sends it to.

## Ideas

- **Turn a long prompt you type often into a skill.** He kept typing a paragraph asking where a thread stands, why it exists and whether anything has changed; `catch up` encodes it. He sends it several times in one thread, and over 200 threads a day pass through it. [theo](https://www.youtube.com/watch?v=oOSVfJ3PUIs)
- **Make the skill decide between `drop` and `continue` against live state.** It fetches origin and checks whether the PR merged or closed, whether the problem still exists on the default branch, whether a teammate is further along, and whether the work still deserves attention. Drop only on clear evidence; borderline means continue. He reports more than half of the threads he sent it to vanished as unneeded. [theo](https://www.youtube.com/watch?v=oOSVfJ3PUIs)
- **On drop, close the PR and issues with a one-line reason, comment on the teammate's PR, then settle the thread as the last tool call.** On any failure it reports the blocker and leaves the thread unsettled. The teammate notice paid off when a teammate's agent had no owner and Theo got a text to finish it. [theo](https://www.youtube.com/watch?v=oOSVfJ3PUIs)
- **Clean up background tasks by recorded handle, never by port, process name or pattern.** Models closing dev servers by pattern killed the real T3 Code instance he was working in. It covers dev servers, watchers, tunnels, temp databases and branches, and leaves shared data and the user's dirty files alone. [theo](https://www.youtube.com/watch?v=oOSVfJ3PUIs)
- **End `continue` with a four-part summary readable in 15 seconds: what it is, where it is, what is left, one next step.** No commit logs or diff play-by-play. Theo's demos show a mobile cold-start PR narrowed to direct connections and a SQLite PR held for power-loss risk. [theo](https://www.youtube.com/watch?v=oOSVfJ3PUIs)
- **Keep `AGENTS.md`/`CLAUDE.md` near empty; put workflows in skills.** Theo compares the file to a global environment variable and a skill to a script you run once. ⚠️ Asserted. [theo](https://www.youtube.com/watch?v=oOSVfJ3PUIs)
- **⚠️ Write the skill description only as a trigger and let the model invoke it, instead of slash-invoking.** He says slash invocation doubles the input (the text after the slash becomes an argument) and blocks stacking skills in most harnesses, and that `disable-model-invocation` is the cause. Asserted, no measurement. [theo](https://www.youtube.com/watch?v=oOSVfJ3PUIs)
