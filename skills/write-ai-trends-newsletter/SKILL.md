---
name: write-ai-trends-newsletter
description: Use when the user asks to write or publish an issue of the AI trends newsletter: the weekly one, a breaking one about an urgent event, or a backfill of what past issues missed.
disable-model-invocation: true
---

# Write the AI trends newsletter

Write an issue of the newsletter from the notes that no issue has covered yet, and publish it as a release of https://github.com/chrisfls/ai-trend-tracker.

## Before

- Work in a clone of chrisfls/ai-trend-tracker, on `master` after `git pull --ff-only`. Publishing needs push access to the repository. `AI_TRENDS_REPO=<owner>/<name>` publishes to a fork instead.
- When the user asks for an up-to-date issue, note the new items first, with the `update-ai-trends` skill.

## Weekly issue

1. Run `scripts/ai-trend-tracker news`. When it lists no notes, tell the user and stop.
2. Read each note it lists, whole.
3. Write `newsletters/<YYYY-MM-DD>.md`, dated today, as `references/newsletter.md` says.
4. Show the user the issue, and publish it only when they ask, with `scripts/ai-trend-tracker publish newsletters/<YYYY-MM-DD>.md`. It creates the release `newsletter-<YYYY-MM-DD>`, unless one exists, and marks the listed items covered in `state.json`, so that the next issue leaves them out.
5. Commit `newsletters/` and `state.json`, and push them to `master`, or open a pull request when the user cannot push there.

- `publish --dry-run` shows the release and the items it would mark, and changes nothing.

## Breaking or backfill issue

A breaking issue reports an urgent event. A backfill issue reports what past issues missed or covered badly. `scripts/run-breaking` looks for breaking events each day by itself, so write one by hand only when the user names the event.

1. Settle the topics. For a backfill where the user names none, propose some, and let the user pick:
   - notes of signal 4 or 5 that no issue covered: `scripts/ai-trend-tracker news --days 90`
   - events of the past weeks that fit "Breaking issue" in `references/newsletter.md`, apart from its 3-day limit, and that no file in `newsletters/` covers. Find them with a web search.
2. Search `newsletters/` for each topic, to see what past issues said.
3. Read the sources of each topic, whole: the note, or the pages on the web.
4. Write `newsletters/breaking-<YYYY-MM-DD>.md` or `newsletters/backfill-<YYYY-MM-DD>.md`, dated today, as `references/newsletter.md` says.
5. Do steps 4 and 5 of the weekly issue with that file. Its release has the file's name, and `publish` marks only the items that the issue links to.
