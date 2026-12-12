---
title: "What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa"
url: https://www.youtube.com/watch?v=4P4T9fvAsmA
source: swyx
kind: video
published: 2026-12-10
words: 1882
tags: [tools, context, evals, cost]
signal: 3
read: full
---

A search-vendor CTO argues agents need a retrieval layer built for agent queries, and reports a completeness benchmark where closed-book agents score 9%, keyword search 28% and semantic search with excerpt extraction 56%. The numbers come from the vendor's own benchmark.

## Ideas

- **Give the agent a search tool that returns the cited excerpt, not the page.** The vendor says a Nobel Prize lookup is about 500 characters of excerpt versus thousands from the page; 10 searches reading 5 pages each is about 860,000 tokens of raw HTML (16K per page). Excerpt extraction plus semantic search cut cost about 28%. ⚠️ Vendor claim.
- **Search with full-sentence, constraint-carrying queries and a retrieval layer that understands them.** Agents average about 12 words per query (10% reach 17+) versus about 3 for people; keyword retrieval returned results violating a constraint (a non-US filter).
- **Measure retrieval with an all-fields-correct completeness benchmark, not hit rate.** Rows count correct only when every field matches the golden answer; closed-book 9%, keyword search 28%, semantic with partnered data 56% (vendor's own). ⚠️ Single vendor benchmark.
- **Assume the model is 4 to 8 months out of date and add search for anything newer.** The vendor says success drops sharply on facts after the training cutoff. ⚠️ Assertion with a vendor chart.
