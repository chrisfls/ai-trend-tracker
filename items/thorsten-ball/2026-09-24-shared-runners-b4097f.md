# Shared Runners

- source: Thorsten Ball (thorsten-ball)
- url: https://ampcode.com/news/shared-runners
- published: 2026-09-24
- kind: post

You can now share a runner with your workspace. Start it with `--share` and everyone in your
workspace can start threads on that machine from ampcode.com.

If you have a machine with GPUs, a Mac that's used to build and sign the iOS app, or a dev box in a
specific network, you can now set it up and the whole team can spawn agents on it:

```
$ amp --no-tui --runner-id macos-builder --share

```

Everyone in your workspace now sees it in the picker under Shared Runners.

With `--amp-env`, a shared runner gets the workspace and project Secrets & Env Vars, but never your
personal ones. That applies to your own threads on it too.

We need to offer a word of warning, though: everyone you share with runs code on your machine as
you, with your files, your credentials, and your logins. Their threads can also work in the same
directories at the same time. So only share a runner with people you'd trust with a shell on that
machine. Even better, give the runner a machine of its own. (Better still: use orbs, so that every
thread gets its own machine.)

Workspace admins can turn off runner sharing in Member Settings.

Read more about sharing a runner in the runner docs.
