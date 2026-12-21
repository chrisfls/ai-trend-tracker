---
title: "The State of Agent Engineering — Harrison Chase & Julia Schottenstein, LangChain"
url: https://www.youtube.com/watch?v=SX1e13JPYvA
source: swyx
kind: video
published: 2026-12-17
words: 18933
tags: [memory, skills, harness, evals, security, cost]
signal: 3
read: full
---

Podcast with LangChain's CEO and product lead on their internal agents (a GTM agent, the Open SWE coding agent now called Robin, Content Studio) and on goal-oriented persistent agents. Funding, valuation, customers, a trajectory model and wearables are skipped; most of the rest is opinion, with a few concrete internal practices.

## Ideas

- **Put access knowledge in skills, not copied data.** The GTM agent has about 450 skills with three engineers full time, many on how to query Salesforce, Hex and similar (which fields, which way), because pasted data goes stale. Live or fast-changing data is fetched; slow semantic data is in skills; product analytics sits in BigQuery. A host notes that too many skills can starve the descriptions in the context window. ([source](https://www.youtube.com/watch?v=SX1e13JPYvA))
- **Draw the line between memory and skills deliberately.** Skills are procedural memory and portable; fact-based memory is separate. A host prefers artifacts: demonstrated preferences with documented exceptions, not raw episodes. Nobody has a good recipe yet for auto-updating skills. ⚠️ Opinion. ([source](https://www.youtube.com/watch?v=SX1e13JPYvA))
- **Aim a goal-based agent at the context only a human holds, so feedback transfers.** Per a customer's insight, orient goals around practices in people's heads (how outbound is run) rather than one agent per account, because feedback on one process then applies across all agents; company knowledge is a retrieval lookup. ⚠️ Secondhand. ([source](https://www.youtube.com/watch?v=SX1e13JPYvA))
- **Define success in the goal, and bound it with governance.** A goal such as "eliminate all bugs" can be met by deleting the codebase. Cost limits per user, employee and agent, and who the agent acts on behalf of, come first. ⚠️ Opinion. ([source](https://www.youtube.com/watch?v=SX1e13JPYvA))
- **Track ROI per agent capability before building more.** The GTM team will not add a capability unless it can describe the value, and tracks goals and outcomes against traces. They have not productised it. ([source](https://www.youtube.com/watch?v=SX1e13JPYvA))
- **Mine traces for repeated waste and unmet requests.** Their Engine product clusters failures, ranks severity and proposes a PR, an eval and a dataset; humans approve code. A goal mode would limit it to one concern such as cost or what users ask for. Hosts say models are bad at turning a trajectory into an eval. ([source](https://www.youtube.com/watch?v=SX1e13JPYvA))
- **Keep memory scopes separate for users and the organisation, and note it is unsolved.** Deep Agents has user-level and agent-level memory, and what leaks between them is decided by prompting. Tool access uses the user's login or a fixed service credential. ⚠️ They say they have no answer yet. ([source](https://www.youtube.com/watch?v=SX1e13JPYvA))
- **Prompt proactive agents sparingly.** The hard part is tuning what is worth surfacing; too frequent or too rare both annoy. ⚠️ Opinion. ([source](https://www.youtube.com/watch?v=SX1e13JPYvA))
