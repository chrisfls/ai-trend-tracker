---
title: "shot-scraper video, to help agents make videos of their work (Datasette Advent Day 13)"
url: https://simonwillison.net/2026/Dec/13/shot-scraper-video/
source: simon-willison
kind: post
published: 2026-12-13
words: 88
tags: [tools, testing, workflow, mcp-vs-cli]
signal: 3
read: full
---

Willison points to `shot-scraper video`, a CLI command that records a video of a scripted browser session, so coding agents can show their work.

## Ideas

- **Give the agent a CLI that records a video from a YAML action script, and have it learn the syntax from `--help`.** `shot-scraper video` takes a YAML list of actions to run against a website while recording. Willison says the format is designed to be easy for agents to write after they read the `shot-scraper video --help` output. He reports no results.
