---
title: "Delete your CLAUDE.md (and your AGENT.md too)"
url: https://www.youtube.com/watch?v=GcNu6wrLTJc
source: theo
kind: pinnacle video
published: 2026-02-23
words: 6377
tags: [context, prompting, harness, testing, evals]
signal: 5
read: full
---

Walks through a study of AGENTS.md/CLAUDE.md files and a live init experiment to argue that repo context files mostly add cost and bias, and that fixes belong in the code base, tools and feedback loops first.

## Ideas

- **Drop LLM-generated context files (`/init` output) and keep only minimal, non-discoverable requirements such as which tooling to use.** The study cited compared developer-written, LLM-generated and no context file on real repo issues: developer files gave about +4% success, LLM-generated files about -3%, and context files raised cost by over 20% through extra exploration and testing. Sources: https://www.youtube.com/watch?v=GcNu6wrLTJc
- **Do not describe in the context file what the agent can find with grep or package.json.** Author ran `/init` on a real project, then asked the same question about the video pipeline with and without the generated file: 1m11s without, 1m29s with, the file only named files slightly earlier. He notes the roughly 20% time penalty matches the study. Sources: https://www.youtube.com/watch?v=GcNu6wrLTJc
- **Delete the context file entirely when trying a new model, then restore only the parts that matter.** Author says each model release lets him delete more of it. Sources: https://www.youtube.com/watch?v=GcNu6wrLTJc
- **Fix the cause before adding a rule: move the thing the agent cannot find, reshape the confusing tool, or attach the missing check to a command the agent already runs (for example add type checking to the existing script).** Order of repair he gives: code base, then tools, then feedback systems (unit, integration, type checks), and the context file last as a band-aid. Sources: https://www.youtube.com/watch?v=GcNu6wrLTJc
- **Avoid naming stacks or tools that are legacy in the context file; the mention biases the agent toward them.** His own file listed tRPC ahead of Convex, so the model reached for tRPC where it should not; he moves it to a "legacy technologies" section. Same reason for not writing negative instructions ("pink elephants"): make the wrong thing hard instead. Sources: https://www.youtube.com/watch?v=GcNu6wrLTJc
- **Seed the context file with a standing instruction to report surprises, then use those reports to fix the code base rather than to grow the file.** The line asks agents to note confusing points in the file; he merges under a fifth of the proposed edits and uses the other four fifths as a signal of what to refactor. Sources: https://www.youtube.com/watch?v=GcNu6wrLTJc
- ⚠️ **Steer with deliberate framing in the file, such as "this app has no users, change the schema freely", even when not literally true, to stop wasteful backfill work.** Asserted from experience; no measurement. Also asserts that asking for step three of a flow unblocks a failing step two. Sources: https://www.youtube.com/watch?v=GcNu6wrLTJc
- ⚠️ **Keep the context sources few (minimal file, few skills, few MCP servers, few third-party rules) so misbehaviour can be diagnosed.** Asserted, not measured. Sources: https://www.youtube.com/watch?v=GcNu6wrLTJc
