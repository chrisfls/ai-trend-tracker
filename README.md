# Agent trends archive

Posts, transcripts and digests from coding-agent practitioners, and the tool that fetches and indexes them. The `ai-trend-tracker` skill of chrisfls-stack-private runs the tool and writes the digests.

- `scripts/ai-trend-tracker`: fetches new posts and videos, lists them, marks them digested and rebuilds `INDEX.md`. Its header documents its commands. It works on this repository from any folder.
- `sources.json`: the practitioners and their feeds.
- `references/notes.md`: how to write a note, and how to brief the subagents that write them. `references/ideas.md`: what counts as an idea.
- `state.json`: every item the tracker has decided on, with its status.
- `items/<source>/`: one Markdown file per cached post or video.
- `notes/<source>/`: one note per item, at the item's filename. Each has front matter (title, url, source, kind, published, words, tags, signal), a one- or two-sentence gist, and its ideas, with ⚠️ on those the author only asserts. Signal rates usefulness to an agent-stack builder, from 1 to 5.
- `INDEX.md`: every note in one table, newest first, with its date, source, kind, signal, tags, title and gist. Start there, and filter by signal or tag with `grep`.
- `digests/`: the digests written from them.

The items are copies of other people's work, for private reading only. Keep this repository private.
