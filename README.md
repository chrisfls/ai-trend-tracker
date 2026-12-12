# Agent trends archive

Posts, transcripts and digests that private-agent-stack's `ai-trend-tracker` fetches from coding-agent practitioners.

- `state.json`: every item the tracker has decided on, with its status.
- `items/<source>/`: one Markdown file per cached post or video.
- `notes/<source>/`: one note per item, at the item's filename. Each has front matter (title, url, source, kind, published, words, tags, signal), a one- or two-sentence gist, and its ideas, with ⚠️ on those the author only asserts. Signal rates usefulness to an agent-stack builder, from 1 to 5.
- `INDEX.md`: every note in one table, newest first, with its date, source, kind, signal, tags, title and gist. Start there, and filter by signal or tag with `grep`.
- `digests/`: the digests written from them.

The items are copies of other people's work, for private reading only. Keep this repository private.
