---
title: "I’m HOOKED on Claude Code Hooks: Advanced Agentic Coding"
url: https://www.youtube.com/watch?v=J5B9UGTuNoM
source: indydevdan
kind: pinnacle video
published: 2025-07-07
words: 6091
tags: [harness, security, workflow, tools]
signal: 3
read: full
---

A demo of the five Claude Code hooks (pre-tool-use, post-tool-use, notification, stop, subagent-stop) used for two things: blocking dangerous tool calls and logging everything an agent does. The second half is commentary on Claude Code staff moving to Cursor and course promotion.

## Ideas

- **Block destructive commands and secret reads in a PreToolUse hook.** A zero-dependency script reads the hook JSON from stdin, matches any `rm` pattern and any tool call touching the `.env` file, and returns a block. In the demo an `rm -rf` request was blocked while the `ls` beside it ran.
- **Write every hook payload to a per-event JSON log.** Pre-tool-use, post-tool-use, notification, stop and subagent-stop each append their raw input to a log file, giving a trace of tool names and inputs. The author had four logs from one prompt and derived a TypeScript interface per log by running parallel subagents over the first 20 lines of each file, keeping the 6K-token chat log out of context.
- **Copy the session transcript from the Stop hook.** The stop payload carries the transcript path, so the hook dumps the whole conversation to `chat.json` after each response. The author says observability of agent runs is what lets you improve prompts and context.
- **Announce stop, subagent-stop and notification events by speech.** Hooks generate a short completion message with an LLM and speak it through a text-to-speech script, so you can leave long jobs and hear each subagent finish or the permission request. The hook also fires in `claude -p` programmatic mode.
- **Keep each hook a standalone single-file script in `.claude/hooks/`.** Python scripts run with `uv` and inline dependencies (Bun or shell would work too), with a `utils/` folder for LLM and TTS helpers, so the hooks need no code from the rest of the repo and are testable alone. Empty matcher means run on every tool; each event takes a list of commands.
