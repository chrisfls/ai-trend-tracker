---
title: "Getting the most out of Opus 5.5"
url: https://www.youtube.com/watch?v=ejjBbaq9RmY
source: theo
kind: video
published: 2026-10-11
words: 6279
tags: [prompting, harness, review, workflow, models]
signal: 4
read: full
---

Reads a vendor usage guide for a new model and demonstrates the author's prompting habits: define done, name the stops, grant permissions up front, and avoid max reasoning.

## Ideas

- **State the finish line, the whole task in one message, and the single condition under which to stop and ask.** Template: what to do, "done means X, Y, Z", "stop and ask only if a test fails for a reason you cannot explain". Without it, his thread did only phase zero of an eight-phase plan and stopped. Sources: https://www.youtube.com/watch?v=ejjBbaq9RmY
- **Add a stopping rule to CLAUDE.md: keep going when a step needs no input, put status notes with the next action, stop only when blocked or before anything destructive.** Vendor-suggested; author pasted it into his own file and pushed to his fleet. Sources: https://www.youtube.com/watch?v=ejjBbaq9RmY
- **Pre-authorize the sensitive steps you know are coming, say what you do not want, and tell the agent to ask if something does not work.** In a 17-minute remote-setup prompt: copying env vars allowed, no spamming his machine with computer use, "ask me if unexpected". He argues models trained not to give up need an explicit out. Sources: https://www.youtube.com/watch?v=ejjBbaq9RmY
- **Drop "think hard" prompts and avoid max effort.** His bench: xhigh averaged 338 tokens per response, max about 5,000; accuracy 78% to 79%; cost 13x, worst case 20x slower. A 6.5-hour thread on max stalled and finished in 10 minutes after dropping to high. Sources: https://www.youtube.com/watch?v=ejjBbaq9RmY
- **Send a follow-up while the agent is running instead of restarting the thread.** Newer models treat interruptions as steering, not as the new task. Sources: https://www.youtube.com/watch?v=ejjBbaq9RmY
- **Give design agents a list of specific patterns to avoid, not "avoid generic looks"; attach screenshots instead of pasting errors.** Vendor example lists banned styles (cream background, italic accent words, pill buttons); he draws on a screenshot and pastes. Sources: https://www.youtube.com/watch?v=ejjBbaq9RmY
- **At the end of a long run read what it needs from you first, ask "what are the risks of merging this today", and ask it to list what it cannot verify; cross-review with another model family.** His bench found other families found more supported issues. Sources: https://www.youtube.com/watch?v=ejjBbaq9RmY
- ⚠️ **Tell the model explicitly to use subagents on large audits; it is less willing otherwise.** Observed by the author; no numbers. Sources: https://www.youtube.com/watch?v=ejjBbaq9RmY
