---
title: "software doesn't need to be readable anymore. it needs to be explainable."
url: https://ghuntley.com/readable/
source: ghuntley
kind: post
published: 2026-10-02
words: 2327
tags: [models, cost, testing, workflow, sandbox]
signal: 3
read: full
---

Podcast write-up arguing that code need not be human-readable if a model can explain it on demand, that strict type systems give agents free back pressure, and that spend should match the model to the task.

## Ideas

- **Pick languages whose compiler verifies for you (Rust, Haskell over Python/Ruby/PHP) so cheaper models stay on the rails.** Compiler errors are fed back to the LLM every loop; he runs GPT on no or low reasoning plus GLM/Kimi for this reason and reports it works. Asserted rather than measured.
- **Route work to the cheapest model that fits the task and buy tokens where they are cheapest.** He uses open-weights models (GLM on a third-party host) for a fraction of the cost and says capability gains have been marginal since roughly the Opus 4 generation. Check zero data retention for company use.
- **Build a simulator first for distributed systems, then make the agent validate against it.** He is rebuilding a source control system in Rust this way and says it kept the agent on the rails "remarkably well".
- **Port code between languages with loops when the result is easy to verify.** Anecdote: a founder ran loops to migrate an ASP.NET Web Forms app that the team had estimated at years, finished in a week.
- ⚠️ **Make a human reviewable by asking a model to explain obfuscated code on request ("explain as to my child, with Python as reference").** Demonstrated on one Haskell function; no review-quality data.
- ⚠️ **Ship a skills pack alongside a breaking language change so agents perform the migration.** Speculative.

Sources: https://ghuntley.com/readable/
