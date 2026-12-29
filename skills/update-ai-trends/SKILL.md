---
name: update-ai-trends
description: Use when the user asks to update the AI trend tracker, or to fetch and note what coding-agent practitioners published lately.
disable-model-invocation: true
---

# Update AI trends

Fetch what the tracker's sources published since its last run, write a note on each new item, and open a pull request with the notes to https://github.com/chrisfls/ai-trend-tracker.

## Before

- Work in a clone the user can push to: their clone of chrisfls/ai-trend-tracker, or a fork from `gh repo fork chrisfls/ai-trend-tracker --clone`. An installed plugin's copy is not one.
- The script needs python3 and curl. Videos need yt-dlp, or the `youtube_transcript_api` command as the fallback. Without either, videos wait, and the first fetch after one is installed takes them. Ask the user before installing one. Repository feeds need git.

## Steps

1. Switch to `master` and run `git pull --ff-only`, from `upstream` in a fork. Then create a branch, `update-<YYYY-MM-DD>`.
2. Run `scripts/ai-trend-tracker fetch`, with `--since <days>` and `--source <name>` when the user gives them. Run it in the background, because reading X takes up to about 20 minutes. Report each feed error to the user. When it exits with 3, it read no account of X, or none of Bluesky: tell the user, and go on.
3. Run `scripts/ai-trend-tracker list`. Each pending item whose note column shows `-` needs a note. When none does, tell the user and stop.
4. Have subagents write those notes, as `references/notes.md` says.
5. Run `scripts/ai-trend-tracker index`, and fix each note it names, until it exits 0.
6. Commit `notes/`, `INDEX.md` and `state.json`, push the branch, and open a pull request to chrisfls/ai-trend-tracker. List in its body the number of new notes, and the title and best idea of each note of signal 4 or 5.

- Never commit `items/`, which Git ignores: the items are other people's work.
- Leave out `done`: it would mark the items digested for everyone who uses the tracker.
