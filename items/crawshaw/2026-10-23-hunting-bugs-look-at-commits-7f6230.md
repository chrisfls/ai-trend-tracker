# Hunting Bugs? Look at Commits

- source: David Crawshaw (crawshaw)
- url: https://blog.exe.dev/commits-not-files
- published: 2026-10-23
- kind: post

BlogOctober 23, 2026Josh Bleecher Snyder

# Hunting Bugs? Look at Commits

Point your agents at changes, then check whether the bugs still exist.

If you’re looking for bugs, you’ll get better results if you focus the agents’ attention.

The usual loop is roughly:

```
for f in files:
  "please look for important bugs, using $f as a starting point"

```

But I've found this to be more effective:

```
for c in commits:
  "please analyze $c for important bugs; validate that they still exist at HEAD"

```

Newsletter

## Get the next post by email.

The exe.dev newsletter: new posts and what we’re building, now and then.
