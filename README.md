# AI trend tracker

Notes on what coding-agent practitioners publish, and the skills that search them and add new ones.

A script polls the blogs, feeds and YouTube channels in `sources.json`, keeps the posts and videos about AI, and caches each one locally. It also follows the Git repositories of projects that shape how people write skills, such as superpowers, and caches what changed in them. On X and Bluesky, it follows the same people and projects. Each week, it caches the discussions that two or more of them take part in, by posting, replying or being quoted. From each of them, it also caches the two other discussions of that week with the most replies. An agent writes a short note on each cached item: its gist, the ideas that someone building an agent stack could adopt, and a signal from 1 to 5 of how useful it is. `INDEX.md` lists every note.

Each week a newsletter picks the ideas worth trying from the new notes. It is published as a release of this repository, `newsletter-<YYYY-MM-DD>`, so watching the repository's releases on GitHub delivers it. Two other kinds of issue come out when needed:

- `breaking-<YYYY-MM-DD>`: an emergency issue, when a daily check finds an event that can't wait, such as spyware in a coding tool.
- `backfill-<YYYY-MM-DD>`: what past issues missed or covered badly.

## Use it

In Claude Code:

```
/plugin marketplace add chrisfls/ai-trend-tracker
/plugin install ai-trend-tracker@ai-trend-tracker
```

In another harness, clone this repository and link each folder of `skills/` into the harness's skills folder.

The skills are commands, such as `/ai-trend-tracker:find-ai-trends context rot` in Claude Code. They load only when you call them, so they add nothing to a session's context until then.

Without an agent, read `INDEX.md`, and filter it by signal or tag with `grep`.

## Skills

Each name links to the skill's instructions.

### Trends

| Skill | What it does |
| --- | --- |
| [`find-ai-trends`](skills/find-ai-trends/SKILL.md) | Answer from the notes, such as "what do practitioners do about context rot?". |
| [`update-ai-trends`](skills/update-ai-trends/SKILL.md) | Fetch what is new, note it, and open a pull request here. |
| [`write-ai-trends-newsletter`](skills/write-ai-trends-newsletter/SKILL.md) | Write a weekly, breaking or backfill issue of the newsletter, and publish it as a release. |

## Contents

- `INDEX.md`: every note, newest first, with its date, source, kind, signal, tags, title, a link to the original and its gist.
- `notes/<source>/`: one note per item, written as `references/notes.md` says.
- `newsletters/`: each issue of the newsletter, as its release published it.
- `references/`: how to write a note and the newsletter, and what counts as an idea.
- `sources.json`: the practitioners, their feeds, and their accounts on X and Bluesky. Its `outlets` are the news sites that the daily check for breaking news reads.
- `state.json`: every item the tracker has decided on, and its status.
- `scripts/ai-trend-tracker`: fetches, lists, indexes and publishes. Its header documents its commands. It needs python3 and curl, git for repositories, yt-dlp for videos, and gh to publish.
- `tests/`: tests of what the script takes from X, Bluesky and news sites, and of how it publishes. Run them with `python3 -m unittest discover tests`.
- `evals/`: tests of the skills, whose results are in `evals.jsonl`.
- `scripts/run-weekly`: the whole week unattended, for a scheduler such as cron or launchd: fetch, note each item with Claude Code, and publish the newsletter. Its header says what it needs.
- `scripts/run-breaking`: the daily check for breaking news, unattended. It reads the most voted Hacker News stories, the headlines of news sites such as TechCrunch, The Register and BleepingComputer, and fixed web searches. It publishes a breaking issue when it finds and confirms an event.

`items/` caches the text of each post and the transcript of each video. They are other people's work, so Git ignores them, and each user keeps their own cache.

## Contribute

Run `update-ai-trends`, or follow its steps by hand. To add a source, add it to `sources.json`. `scripts/ai-trend-tracker resolve <url>` finds a site's feeds. An account on X or Bluesky is a feed too, such as `{"kind": "x", "handle": "poteto"}`. To add a news site to the daily check, add its name and feed to `outlets`, and run `scripts/ai-trend-tracker headlines` to see what it gives.
