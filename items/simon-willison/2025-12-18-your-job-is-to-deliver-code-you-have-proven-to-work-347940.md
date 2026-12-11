# Your job is to deliver code you have proven to work

- source: Simon Willison (simon-willison)
- url: https://simonwillison.net/2025/Dec/18/code-proven-to-work/
- published: 2025-12-18
- kind: pinnacle post

# Simon Willison’s Weblog

Newsletter

Sponsored by: Oracle — Give your AI a second brain every tool can share via MCP. Build yours

## Your job is to deliver code you have proven to work

18th December 2025

In all of the debates about the value of AI-assistance in software development there’s one
depressing anecdote that I keep on seeing: the junior engineer, empowered by some class of LLM tool,
who deposits giant, untested PRs on their coworkers—or open source maintainers—and expects the “code
review” process to handle the rest.

This is rude, a waste of other people’s time, and is honestly a dereliction of duty as a software
developer.

Your job is to deliver code you have proven to work.

As software engineers we don’t just crank out code—in fact these days you could argue that’s what
the LLMs are for. We need to deliver code that works—and we need to include proof that it works as
well. Not doing that directly shifts the burden of the actual work to whoever is expected to review
our code.

#### How to prove it works

There are two steps to proving a piece of code works. Neither is optional.

The first is manual testing. If you haven’t seen the code do the right thing yourself, that code
doesn’t work. If it does turn out to work, that’s honestly just pure chance.

Manual testing skills are genuine skills that you need to develop. You need to be able to get the
system into an initial state that demonstrates your change, then exercise the change, then check and
demonstrate that it has the desired effect.

If possible I like to reduce these steps to a sequence of terminal commands which I can paste, along
with their output, into a comment in the code review. Here’s a recent example.

Some changes are harder to demonstrate. It’s still your job to demonstrate them! Record a screen
capture video and add that to the PR. Show your reviewers that the change you made actually works.

Once you’ve tested the happy path where everything works you can start trying the edge cases. Manual
testing is a skill, and finding the things that break is the next level of that skill that helps
define a senior engineer.

The second step in proving a change works is automated testing. This is so much easier now that we
have LLM tooling, which means there’s no excuse at all for skipping this step.

Your contribution should bundle the change with an automated test that proves the change works. That
test should fail if you revert the implementation.

The process for writing a test mirrors that of manual testing: get the system into an initial known
state, exercise the change, assert that it worked correctly. Integrating a test harness to
productively facilitate this is another key skill worth investing in.

Don’t be tempted to skip the manual test because you think the automated test has you covered
already! Almost every time I’ve done this myself I’ve quickly regretted it.

#### Make your coding agent prove it first

The most important trend in LLMs in 2025 has been the explosive growth of coding agents—tools like
Claude Code and Codex CLI that can actively execute the code they are working on to check that it
works and further iterate on any problems.

To master these tools you need to learn how to get them to prove their changes work as well.

This looks exactly the same as the process I described above: they need to be able to manually test
their changes as they work, and they need to be able to build automated tests that guarantee the
change will continue to work in the future.

Since they’re robots, automated tests and manual tests are effectively the same thing.

They do feel a little different though. When I’m working on CLI tools I’ll usually teach Claude Code
how to run them itself so it can do one-off tests, even though the eventual automated tests will use
a system like Click’s CLIRunner.

When working on CSS changes I’ll often encourage my coding agent to take screenshots when it needs
to check if the change it made had the desired effect.

The good news about automated tests is that coding agents need very little encouragement to write
them. If your project has tests already most agents will extend that test suite without you even
telling them to do so. They’ll also reuse patterns from existing tests, so keeping your test code
well organized and populated with patterns you like is a great way to help your agent build testing
code to your taste.

Developing good taste in testing code is another of those skills that differentiates a senior
engineer.

#### The human provides the accountability

A computer can never be held accountable. That’s your job as the human in the loop.

Almost anyone can prompt an LLM to generate a thousand-line patch and submit it for code review.
That’s no longer valuable. What’s valuable is contributing code that is proven to work.

Next time you submit a PR, make sure you’ve included your evidence that it works as it should.

Posted 18th December 2025 at 2:49 pm · Follow me on Mastodon, Bluesky, Twitter or subscribe to my
newsletter

## More recent articles

- dbshare.town publishes SQLite databases via AT Protocol and Bluesky - 9th December 2026
- A web app for running live transcription through Cohere Transcribe 2 - 7th December 2026
- Lenny's Podcast: Coding is solved—now what do we do? - 29th November 2026
- Code-driven AI illustrations are more useful than images from dedicated image models - 28th
  November 2026

This is Your job is to deliver code you have proven to work by Simon Willison, posted on 18th
December 2025.

Part of series My open source process

- Things I've learned about building CLI tools in Python - Sept. 30, 2023, 12:12 a.m.
- Publish Python packages to PyPI with a python-lib cookiecutter template and GitHub Actions - Jan.
  16, 2024, 9:59 p.m.
- A selfish personal argument for releasing code as Open Source - Jan. 24, 2025, 9:46 p.m.
- Your job is to deliver code you have proven to work - Dec. 18, 2025, 2:49 p.m.

code-review 20 programming 160 careers 85 ai 2,356 generative-ai 2,091 llms 2,055
ai-assisted-programming 409 ai-ethics 351 vibe-coding 105 coding-agents 274

Next: Cooking with Claude

Previous: Gemini 3 Flash

### Monthly briefing

Sponsor me for $10/month and get a curated email digest of the month's most important LLM
developments.

Pay me to send you less!

Sponsor & subscribe

- Disclosures
- Colophon
- ©
- 2002
- 2003
- 2004
- 2005
- 2006
- 2007
- 2008
- 2009
- 2010
- 2011
- 2012
- 2013
- 2014
- 2015
- 2016
- 2017
- 2018
- 2019
- 2020
- 2021
- 2022
- 2023
- 2024
- 2025
- 2026
-
