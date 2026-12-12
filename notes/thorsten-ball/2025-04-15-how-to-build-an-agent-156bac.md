---
title: "How to Build an Agent"
url: https://ampcode.com/notes/how-to-build-an-agent
source: thorsten-ball
kind: pinnacle post
published: 2025-04-15
words: 5571
tags: [harness, tools, workflow, prompting]
signal: 4
read: full
---

Walks through building a code-editing agent in under 400 lines of Go: a loop, a tool registry and three file tools, with no hidden secret behind agents.

## Ideas

- **Build the agent as a plain loop: send the whole conversation, execute every `tool_use` block, append `tool_result` blocks, and return to the user only when a turn has no tool calls.** The author's Go loop runs in about 90 lines and already reads files and answers questions about a repo unprompted; the API is stateless, so the harness owns the conversation. Source: [How to Build an Agent](https://ampcode.com/notes/how-to-build-an-agent)
- **Define each tool as name, rich description (when to use, when not, what it returns), JSON schema generated from a typed input struct, and an executor function.** Schemas come from reflection on a Go struct so description and type stay in one place; tool errors go back to the model as `is_error` results instead of crashing. Source: [How to Build an Agent](https://ampcode.com/notes/how-to-build-an-agent)
- **Keep the toolset tiny (`read_file`, `list_files`, `edit_file` by string replace) and let the model combine them.** With three tools (about 300 lines) Claude chains list, read and edit on its own, e.g. creating `fizzbuzz.js` or finding the Go version in `go.mod`, with no instruction like "read files named in the prompt". Source: [How to Build an Agent](https://ampcode.com/notes/how-to-build-an-agent)
- **Choose tool shapes by what the model prefers, found by experiment.** The author used `old_str`/`new_str` replacement because Claude 3.7 "loves replacing strings", and marks directories with a trailing slash in `list_files`; any format works if the model can read it, so test for tokens and clarity. Source: [How to Build an Agent](https://ampcode.com/notes/how-to-build-an-agent)
