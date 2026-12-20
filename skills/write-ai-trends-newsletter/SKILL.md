---
name: write-ai-trends-newsletter
description: Use when the user asks to write or publish the AI trends newsletter, the tracker's weekly GitHub release.
disable-model-invocation: true
---

# Write the AI trends newsletter

Write an issue of the newsletter from the notes that no issue has covered yet, and publish it as a release of https://github.com/chrisfls/ai-trend-tracker.

## Before

- Work in a clone of chrisfls/ai-trend-tracker, on `master` after `git pull --ff-only`. Publishing needs push access to the repository. `AI_TRENDS_REPO=<owner>/<name>` publishes to a fork instead.
- When the user asks for an up-to-date issue, note the new items first, with the `update-ai-trends` skill.

## Steps

1. Run `scripts/ai-trend-tracker news`. When it lists no notes, tell the user and stop.
2. Read each note it lists, whole.
3. Write `newsletters/<YYYY-MM-DD>.md`, dated today, as `references/newsletter.md` says.
4. Show the user the issue, and publish it only when they ask, with `scripts/ai-trend-tracker publish newsletters/<YYYY-MM-DD>.md`. It creates the release `newsletter-<YYYY-MM-DD>`, unless one exists, and marks the listed items covered in `state.json`, so that the next issue leaves them out.
5. Commit `newsletters/` and `state.json`, and push them to `master`, or open a pull request when the user cannot push there.

- `publish --dry-run` shows the release and the items it would mark, and changes nothing.
