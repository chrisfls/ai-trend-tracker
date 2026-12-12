---
title: "How I program with Agents"
url: https://crawshaw.io/blog/programming-with-agents
source: crawshaw
kind: pinnacle post
published: 2025-06-08
words: 4501
tags: [harness, tools, sandbox, parallelism, review, context]
signal: 5
read: full
---

Defines an agent as a for loop around an LLM with environment feedback, and reports what a small tool set, a schema comment and containerized parallel agents did in real work.

## Ideas

- **Treat an agent as a loop with feedback tools, and give it a small core set: `bash`, `patch`, `todo`, browser tools (navigate, eval, logs, screenshot), `keyword_search`, `codereview`.** Agents navigate with find, cat, grep and commit with git via bash; compiler and test feedback cut syntax errors and invented interfaces, and the agent can screenshot the page and tweak CSS or read server logs to find a panic and add a test. Source: [How I program with Agents](https://crawshaw.io/blog/programming-with-agents)
- **Add a three-sentence description of a non-obvious convention at the top of the file the agent edits.** The agent inconsistently followed his "every table has one JSON `Data` column, all others generated" SQL style; one comment stating that, plus comments marking exceptions, improved behaviour "dramatically". Source: [How I program with Agents](https://crawshaw.io/blog/programming-with-agents)
- **Review agent output for security and scale; state the correction in one sentence and let it redo.** A GitHub-app auth task done with 3-4 feedback messages had an authorization hole (users could see repos they could not access) and per-repo API calls that grew with users; the root cause was the author's own constraint (no per-user tokens), so he removed it. The work took about a day instead of a week. Source: [How I program with Agents](https://crawshaw.io/blog/programming-with-agents)
- **Run agents in containers, each with a copy of the source, and extract git commits from them, so many agents run in parallel and cannot reach real credentials.** Local agents need permission babysitting (e.g. production credentials on the machine, an unauthenticated localhost server reachable via approved curl) and serialize work. Example: a second agent told only "this is ugly, please make it less ugly" with a screenshot, merged after a rebase it resolved itself. Source: [How I program with Agents](https://crawshaw.io/blog/programming-with-agents)
- **Make the diff view editable, give shell/ssh access to the container, and send line-level review comments back to the agent as feedback.** Used for cleanup of agent commits; web terminal and a `vscode://` link open the container in a normal IDE. ⚠️ Described from his own tool, no metrics. Source: [How I program with Agents](https://crawshaw.io/blog/programming-with-agents)
- **Budget for latency and cost:** a single-sentence request becomes tens of thousands of intermediate tokens and several minutes per turn; his last significant agent commit cost $1.15 in API credits. Source: [How I program with Agents](https://crawshaw.io/blog/programming-with-agents)
- ⚠️ **Rethink code review, which no longer does even what it barely did before.** Asserted in the closing note with no replacement shown. Source: [How I program with Agents](https://crawshaw.io/blog/programming-with-agents)
