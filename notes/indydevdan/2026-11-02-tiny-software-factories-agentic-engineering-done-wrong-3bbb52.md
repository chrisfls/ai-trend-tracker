---
title: "Tiny Software Factories: Agentic Engineering DONE WRONG"
url: https://www.youtube.com/watch?v=1v7ldJiyH-Y
source: indydevdan
kind: video
published: 2026-11-02
words: 4095
tags: [harness, workflow, tools, context, ux]
signal: 3
read: full
---

Lesson one of a paid course (a sneak peek): a template "tiny software factory" with a durable agent on the right, a list of pages on the left and generated pages in the centre, built for one problem with the human near the loop. The author labels the shortcuts as deliberate anti-patterns for speed.

## Ideas

- **Give the agent a matching tool for every UI control (agent access parity).** In the demo one prompt made the agent disable all its own coding tools (read, write, edit, bash) and raise its thinking level, and the settings page showed both changes; it also changed themes and navbar layout the same way. The author warns self-modification is dangerous unless you cap it.
- **Expose the core four in a settings panel.** Context (auto compaction at 200K in the background, forced at 500K), model and thinking level by tier, the editable system prompt, and the full tool list with descriptions and parameters are all visible and changeable.
- **Compose the harness from capability slices.** The agent is the default coding agent plus factory, pages, image-generation and factory-control slices, so coding tools can be turned off for a product agent.
- **Keep scheduled prompts as the simplest repeat-work mechanism.** A cron entry is a name, a schedule and a prompt; one per minute added a new concept file to each language folder while the browser was closed.
- **Accept the shortcuts knowingly.** One agent, cron inside the server, a JSON config, agent-written pages, SQLite on one box and bash in the codebase get to value fast and each breaks somewhere; the author calls it a near-loop local maximum, not a scalable design. ⚠️
