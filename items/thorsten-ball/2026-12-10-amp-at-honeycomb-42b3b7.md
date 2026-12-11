# Amp at Honeycomb

- source: Thorsten Ball (thorsten-ball)
- url: https://ampcode.com/notes/amp-at-honeycomb
- published: 2026-12-10
- kind: post

I joined Honeycomb in May after a few years as Field CTO at Swarmia. In that role, I spent a lot of
words and a lot of breath telling engineering leaders that handing everyone an AI tool and saying
“go faster” wasn’t a plan. Arriving at Honeycomb, I was about to find out whether I was right.

My remit at Honeycomb is, roughly, everything about AI operations in R&D, and that has turned out to
be more about people and process than about tools. By July, when we ran a developer survey,
engineers were already running several agents at once on local environments that couldn’t keep up,
which left them testing changes in preview deployments of our web app, built for each pull request,
instead of on their own machines. A growing number had started to say they were losing track of the
code their team was shipping.

Neither complaint showed up in a throughput chart.

The laptop problem turned out to be about feedback more than about capacity: running several agents
at once is what the tools are good at now, and doing it on local environments that couldn’t keep up
meant pushing a change and waiting for a deployed preview before anyone, human or agent, learned
whether it worked.

More existentially: engineers described feeling more siloed than they used to and less sure they
understood the changes landing in the system, and reading the diff after the fact turned out to be a
poor way to build that understanding, since you can review a change carefully and still not know why
it looks the way it does.

Amp solves both of these for us, and a third thing as well: Anthropic, whose models our engineers
used through Claude Code, asked us over the summer to start spending five times as much or more,
overnight. Amp did nothing to get us out of it immediately, but it gives us the ability to offer
people a choice of models without switching development tools. The next time a single vendor sets
terms that fast, we’ll have somewhere else to go. (Admittedly, buying a vendor tool to get out of
vendor lock-in is funny, and people on the team said so.)

This post is about how we ended up with Amp, a coding agent that runs in the cloud, and what
happened after we did.

## How we ended up with Amp, and what it took off the table

Dean Strelau, tech lead on our Engineering Enablement team, put Amp on his list of things to try in
the fall of 2025, before it had orbs. He didn’t follow it closely until it did; by summer 2026 he’d
brought it to the team.

Not everyone was sold. The worries were reasonable—that we’d lose our understanding of the codebase,
that our coding muscles would atrophy, that at two in the morning something would be broken and
nobody would know why—and at an observability company these fears hit harder, because our whole
product exists to help people understand what their systems are doing.

Those worries were unfounded, as Amp quickly addressed the major problems I described
earlier—multi-agent development, knowledge siloing, and model optionality—and the engineering time
we’ve spent getting it running approaches zero next to what remote development alone would have cost
us.

I watched Stripe build its remote development environment a few years ago; AI would make that easier
today, but it would still be a project with a headcount attached absent an off-the-shelf solution.
For Honeycomb, Amp’s orbs, which are cloud machines the agent works in, give us the environment and
take the strain off people’s laptops.

Amp’s threads handled much of the rest. A thread is a shareable record of a working session with the
agent: someone starts one, turns on multiplayer so teammates can type into it too, and drops the
link in Slack, which means a change shows up with the conversation that produced it. When
Engineering Enablement, the team that builds the developer tooling the rest of engineering uses,
improves the shared development setup, they merge a PR and it rolls out to everyone, with no Zoom
call to work out how somebody’s AWS config ended up the way it did.

## Autobots, and what we gave up by making review optional

The clearest example of what Amp changed is Autobots, the internal platform Engineering Enablement
built for automating pieces of the software development lifecycle: it reviews pull requests, works
out why a build broke, and turns tickets into draft PRs. The team kicked off the project in April,
working with Claude Code, and moved their own development onto Amp as a dogfooding effort: by
October, 220 of the 240 PRs merged to the Autobots repo linked an Amp thread. The throughput of that
small team over that short period, compared with any other team, was remarkable.

Engineering Enablement is also where we’ve been most willing to try new ways of working. The big
project of Q3 was making human code review optional, so that authors decide how much review a change
needs. Places where a mistake is hard to undo, like storage internals and database migrations,
became designated danger zones that are never auto-approved.

## Change management

We rolled Amp out in rings, starting with Engineering Enablement, then a circle of “friends and
family” who were willing to put up with rough edges and say so, and finally all of R&D and parts of
the company beyond it. More than a hundred people were using it by early November. Each ring found
problems the one before it couldn’t have, and by the time Amp reached everyone, the people answering
questions about it had mostly hit the answers themselves.

The Amp team ships improvements at a pace that is hard to keep up with, so we stayed in constant
touch with them, reading what was new and sending feedback often enough that they came to expect it.
Much of the rest of the work was unglamorous, starting with getting our core monorepo to work in
orbs at all, so that an agent in an orb session could boot the application and check its own work.
Once that worked we stopped supporting local development in most cases and steered engineers toward
previewing their changes in orbs. Maintaining two environments means neither gets good, and with
one, an improvement Engineering Enablement merges reaches everybody at once. Anyone who prefers to
keep working locally can, and is on the hook for debugging their own setup.

The human side took at least as much attention. We recently started a weekly “AI storytime,” a short
live session of tips, wins, and losses. We’ve consistently staffed a #tech-amp Slack channel and
made clear that Engineering Enablement would be quick to respond there. We published an AI
expectations document that says plainly that using AI is part of the engineering job, sets
milestones for the end of this year, and asks teams to look for ways of working that keep
collaboration and knowledge sharing intact, which matters to me given that the other complaint in
our survey was people feeling more siloed than they used to.

## What we’re learning

I gave a talk in London earlier this year about bottlenecks, how they have always existed, and how
AI is moving them to new parts of the process. At Honeycomb, the Engineering Enablement team now
ships fast enough to catch people off guard with their changes, and their reaction is reasonable,
because change is arriving faster than anyone can decide whether it’s a good change. The natural
response is to add a waiting period or an approval step, and I understand the instinct even though
it amounts to capping a velocity we worked hard to reach. At some point, the business does get to
ask how much change is the right amount, internally and for customers, and I don’t have a formula
for that.

What I do have is Eliyahu Goldratt’s Theory of Constraints, which says that every system has one
step limiting how fast the whole thing can go, and that when you fix that constraint, another takes
its place. A year ago, that step was writing code, then it was code review, and now it looks like
the organization’s capacity to absorb change.

## Where to look for your next bottleneck

Our July survey named code review as the most frequently cited bottleneck across seven teams, and
I’d have guessed as much even without the survey. Your constraint may be somewhere else entirely,
and the way to find it is less sophisticated than it sounds. Ask your engineers what slowed them
down last week, in a form they can answer in a minute, and make it easy enough that they’ll do it
more than once. Then look at where work waits once the code is written: how long a pull request sits
before anyone looks at it, how long it sits between review rounds, how long a merged change waits to
deploy. Most teams I’ve seen have a place where work spends days doing nothing.

## What I still can’t show you

AI writ large has easily doubled engineering throughput at Honeycomb. My prediction is that, with
Amp, pull request volume at Honeycomb will grow a further 2-4x over the next six months. Amp will
play a part, and so will the work Engineering Enablement is doing, and alas, there’s no tidy way to
separate the two. I’m still looking for the KPI that magically moves when you spend money on this,
and when the business asks why we’re spending more on yet another AI thing, my best answer so far is
to ask whether they understand what it would cost us to build this ourselves. If we’re being honest,
that persuades some people and leaves others unconvinced.

What I’m most curious about is what happens at that pace of change, because some new bottleneck is
going to turn up, human or otherwise, and I’d like to find it before it finds us.

I want to reiterate: Amp’s success at Honeycomb is thanks to Dean, Quail, Elliot, and the rest of
the Engineering Enablement team. I just get to write the blog post.
