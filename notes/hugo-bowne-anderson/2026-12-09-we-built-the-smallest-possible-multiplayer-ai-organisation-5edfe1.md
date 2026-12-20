---
title: "We Built the Smallest Possible Multiplayer AI Organisation"
url: https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer
source: hugo-bowne-anderson
kind: post
published: 2026-12-09
words: 4657
tags: [memory, context, skills, security, harness, subagents]
signal: 4
read: full
---

A write-up of UBIK, a shared always-on agent for a two-person organisation, built on a GitHub repo, a Turso database and an API that personal agents plug into. The post gives a detailed design: small always-loaded context files, a log-extract-promote loop, gated actions and a restricted write scope, plus principles the authors expect to change. It has no evaluation data, and ends with course promotion.

## Ideas

- **Load a few small context files every turn and search for the rest.** Each thread loads four plain-text files (`UBIK.md`, `HUGO.md`, `ELEANOR.md`, `MEMORY.md`), which the agent can rewrite. Everything else, including twice-daily chat archives, notes and issues, is reached through hybrid search (BM25 plus embeddings). The authors cite Lance Martin's finding that bloated injected files burn tokens, carry stale errors and weaken adherence. [post](https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer)
- **Run a log, extract, promote loop and prune the skill library.** Log the full record including human corrections, run background passes that edit and enrich context, and promote recurring lessons into AGENTS.md, skills or memory. A curator runs twice a week, prunes unpinned skills unused for 100 days, and updates skills imported from public repos. ⚠️ No measured effect. [post](https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer)
- **Set restraint by default for a shared agent in chat.** UBIK kept posting unsolicited critiques when one person dropped a link for the other. They added a top-level "restraint by default" directive and a rule that addressing each other is "a signal, not a veto". A small fast model decides whether to speak. [post](https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer)
- **Gate outward actions and restrict the write scope.** Emailing outside the team, installing a skill, making a page public and anything a reflex flags each need a 1-click approval, and are blocked for background routines and subagents. UBIK writes only to five folders, while application code, deployment config and AGENTS.md are locked. External skills are instructions-only. [post](https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer)
- **Screen external content with a small model, and allowlist email senders.** A fast model scans web pages and PDFs for hidden instructions and reviews routine scripts for risk. The mailbox drops unlisted or spoofed senders before the model sees them, and treats external mail as archive-only. [post](https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer)
- **Keep memory in plain Markdown in git so the model can be swapped by a one-line config change.** The authors call this "own your context, rent your intelligence". [post](https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer)
- **Record the principle behind each decision so agents handle the next case.** Reasoning for each settled call goes into `MEMORY.md` or `UBIK.md`, so only 51-49 decisions reach a human. ⚠️ Asserted. [post](https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer)
- **Judge results through external scenarios, and separate explorer, prover and verifier roles.** They cite a Stanford and Northeastern finding that splitting the same agents into exploration, proving and independent verification teams raised accuracy from 35% to 78%, and that agents reading each other's work too early fell into groupthink 3× as often. ⚠️ Secondhand. [post](https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer)
- **Make decisions durable artifacts, not chat.** Anything that matters becomes a note or GitHub issue, since coding agents read GitHub rather than Telegram. [post](https://hugobowne.substack.com/p/we-built-the-smallest-possible-multiplayer)
