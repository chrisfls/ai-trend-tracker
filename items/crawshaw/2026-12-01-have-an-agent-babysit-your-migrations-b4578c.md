# Have an Agent Babysit Your Migrations

- source: David Crawshaw (crawshaw)
- url: https://blog.exe.dev/autopilot-migrations
- published: 2026-12-01
- kind: post

We all have intelligence on tap now. What’s less appreciated is that we have executive function on
tap, too.

It has never been easier to write code. But deploying code is still scary, so a few months ago we
wrote an agent called Athena, which oversees every deployment. This freed us to do CD with
confidence that if anything went wrong, it would be noticed and escalated. It works great. But it
wasn’t enough.

The main responsibilities of a software engineer at exe today are ownership, insight, and risk
management.

Careful risk management often involves a multi-stage migration. For example:

- Start dual writes
- Backfill data
- Use feature flags to control where reads occur
- Slowly ramp up the feature flag
- Remove the feature flag
- Stop dual writes
- Remove the extraneous data

These stages might involve landing a commit, waiting for it to deploy to all systems, and/or
monitoring the results.

Agents make it easy to write the code for all of these commits. Athena makes it easy to get
individual commits deployed. But until recently, engineers still had to nudge every step of this
process along.

The result was predictable: Migrations were a drag. They got started, but not completed. We took
shortcuts.

What is needed to finish migrations is as much about executive function as it is about intelligence.
It means remembering what you were doing, making decisions, and moving the ball forward day after
day.

This is exactly the sort of attention-fracking misery that leads to task management explosion and
ETOOMANYTHINGS. And this is also a thing that an agent can do. An engineer has many things on their
mind, but an agent can focus on one with relentless patience and attention to detail.

We have introduced this at exe as nothing more than a skills file. All exe engineers do their work
on exe VMs, which are long-lived and persistent, so the agent that wrote the code can also be asked
to complete the rollout work end to end. And it can just...do it.

To make this possible, we front-load all of the planning and decision making while a human is still
paying attention. That means writing the entire branch of commits, including later ones that cannot
(yet) be safely rolled out. We plan every step of the migration, including which signals to watch
and when, if ever, a human needs to assess the situation and confirm what happens next.

This was always the right approach to migrations. Now it has a visceral payoff. In a single session,
you can now "ship" an entire migration that will take a week to roll out, have confidence that your
further attention will only be tapped if it is actually necessary, and know that the migration will
be driven all the way to completion.

Having an agent involved in timing decisions also helps with team sanity. The skill instructs the
agent to do all risky work during normal working hours, early in the day and week. No holidays. (We
do the same for Athena and continuous deployment.) If something goes wrong, the humans are awake and
working and ready to jump in.

The net effect is that we ship code more safely, with less human attention and with more
follow-through.
