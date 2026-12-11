# My Jev Pi Durable Agent CURATES News: HYPE, FACT, or SIGNAL

- source: IndyDevDan (indydevdan)
- url: https://www.youtube.com/watch?v=OLqP8jxJ0Wc
- published: 2026-10-19
- kind: video

## Description

Proactive agents don't wait for you to work. They work for you, then wait. While everyone else is stuck prompting back and forth in the loop, the best engineers are moving from in the loop, to near the loop, to completely out loop.

🚀 PUSH YOUR AGENTIC ENGINEERING TO OUT LOOP
• IA3 Phase 3 Presale Deal Is Live: https://agenticengineer.com/infinite-agentic-engineering?y=OLqP8jxJ0Wc

🎥 VIDEO REFERENCES
• Durable News Agent codebase: https://github.com/disler/pi-durable-news-agent
• Durable Pi video (previous video): https://youtu.be/DNDYYHsypZg

Most engineers are still babysitting AI in a terminal while drowning in clickbait, slop, and attention theft. Stop waiting on your agents, and stop letting your agents wait on you. 🔥

Proactive agents don't wait for you to work. They work for you, then wait. While everyone else is stuck prompting back and forth in the loop, the best engineers are moving from in the loop, to near the loop, to completely out loop.

🤖 In this video, IndyDevDan breaks down how to filter through AI hype, facts, and actionable signal using a custom Durable News Agent built on Pi Durable and the open-source pi agent harness. Instead of acting like another chat window, this system runs nonstop every single minute as a cron agent on an M4 Mac mini AI agent box and inside an exe.dev AI agent sandbox.

🔥 A proactive agent is a durable agent plus a trigger inside a sandbox. Because the agent lives behind a SQLite-backed server API, both the browser generative UI and the terminal TUI act as thin, detached clients synced in real time. My hands are off the keyboard, and the system is gathering, filtering, ranking, and curating high-signal engineering news for me without me.

🛠️ Code is now infinitely cheap and copyable. What separates elite builders today is taste, judgment, and system architecture. To protect your time and token budget, we put a fast, dirt-cheap jev classifier in front of our language models. At sub-half-second latency, jev gates irrelevant stories, deduplicates coverage, verifies claims across sources, and scores every item across three distinct buckets: hype, facts, and true actionable signal.

💡 Key takeaways:

In, Near, Out Loop: The ultimate measure of your agentic engineering skill is how many autonomous threads of work run on your behalf around the clock. Proactive agents are the missing bridge between in-loop prompting and full out loop autonomy.

Hype vs. Facts vs. Signal: Hype is unfounded excitement. Facts are objectively true (like a massive math proof dump) but not always actionable today. Signal is high-leverage information you can act on right now (like a new state-of-the-art model rollout).

The Jev Pipeline: Using a jev classifier at every stage (gather, gate, dedupe, rank) keeps tokenomics razor thin so a cron agent can sweep every minute without burning cash on expensive LLM calls.

Detached Client Architecture: Built in layers with SQLite, Pi Durable, a custom pi agent harness, and a unified SDK that powers the web generative UI, terminal TUI, CLI, and cron triggers across a local Mac mini AI agent or a cloud exe.dev AI agent sandbox.

Data Flywheel and Taste Tuning: Upvote or downvote news cards, dynamically adjust keyword and source weights in plain chat, and let two-way prompting continuously sharpen what your durable agents surface next.

🌟 Don't let AI noise steal your focus, and don't lose faith in your software engineering fundamentals. Build the system that builds the system. Clone the Durable News Agent repo, wire up your own taste profile, and start transitioning your workflow from in the loop, to near the loop, to out loop.

Stay focused and keep building.
- IndyDevDan

📖 Chapters
00:00 Proactive Agents - In, Near, Out Loop
01:23 Durable News Agent
05:15 Build With Taste - Hype, Facts, Signal
06:58 Software Architecture Still Matters
08:25 Building Software in Layers
10:26 Jev Everywhere, Results Everywhere
11:17 Measure Your Agentic Engineering
12:25 Building Useful Product
18:27 Durable Agents Are Powerful

#agenticengineering #softwareengineering #aiagents

## Transcript

Greetings, engineers! With you Indie Dev Dan. In the AI ​​era, there is already exponentially more
noise than useful signals. A bunch of clickbait, overrated technology, and attention-grabbers.
You've probably encountered this before. I—I was definitely in trouble. As an engineer, you know
that your time and attention are your most important resources . In this video, I want to show you
how I sift through the hype and facts , relying on a crucial new technology— proactive agents. But
the main lesson of this video is more important than the tools we'll use. The best engineers move
from the “person in the loop” model to the “person near the loop” and then to the “person outside
the loop.” In the cycle, near it, outside it. Why is this transition so important? Because with the
right technology, your agents can autonomously perform 80% or more of your current work. The problem
is that moving from “in the loop” to “out of the loop” is a difficult challenge. This is where
proactive agents come to the rescue. Proactive agents don't wait for you to start working. They work
for you and then wait. And when you're ready, you intervene, get a result, provide feedback, and
move on. If you want to understand how to improve your agent developments by moving from “in the
loop” to “near” and “ out,” stay with us and we’ll filter out the noise with Durable News Agent.
What if your agents never stopped? So, let's open the application: you see a typical agent on the
right and a generative interface on the left. As you can see, our news agent just discovered a
recent full Gemini announcement for Argon, released via their API. It's very powerful, but at first
glance it doesn't seem like anything special. It may seem like it's just a copy of ChatGPT. Don't
rush. We can access this agent in two ways. You see, I'm not actually working on my device. I'm
actually browsing the URL on my M4 Mac mini. This means that the browser we see is a disconnected
client. Let's move on. This is what it really means to be a proactive agent. He doesn't wait for my
work. If you open my terminal, you'll see something truly amazing. My agent in the terminal and in
the browser are synchronized with each other. Why are they synchronized? Because both of them are
just customers. My real agent runs on my M4 Mac mini. The browser and my terminal interface you see
are running on a GPT -6 Luna and connected to my persistent agent running directly on the M4. That's
the power of what we have. And you see, you know, my hands are not on the keyboard . Every minute,
at every cron interval, the job is simply executed. She doesn't wait for me to start working. It
works for me and then waits for the next execution to start. This agent is proactive. It is built
into the system. It's more like a product that works without me, but for me . It really is that
simple. A proactive agent is a persistent agent plus a trigger in the sandbox. We can quickly
refresh the page and get all the latest information. This agent is permanent. It is supported by
SQLite databases. It is any database you want. What we are using now is just a client. This is a
lightweight interface to the API that houses a real persistent agent. This was the topic of last
week's video, where we looked at another resident agent who was also proactive. And you know what?
We're focusing on this again because it's a high-performance agent technology that's critical to
moving from the "in-the- loop" state we're in now to the "alongside the loop" state we're in now ,
and ultimately to the " out-of-the-loop" state. Thanks to increasing intelligence and decreasing
costs. It's been working for me for over a day. Constantly collects news, filters it, using Jev as a
key part of the pipeline to filter more expensive queries to the language model. Although this is a
very cheap Luna model, it is still a query to the language model that consumes tokens, computation,
and therefore money. So we put Jev in front to filter, sift, and search for the right pieces of
information. And this allows us to smoothly transition from “in the loop” to “out of the loop.” The
system works for me without my participation. So, a fairly standard interface. This is the usual
modern user interface that you are probably used to. We have an agent on the right or left, and in
the other part, a generative interface. You see, we have a nice timeline here. We'll break down the
actual feature set because how something is built is more important than what you build. Because, as
you know, code is now infinitely cheap and infinitely copied. The tendency to reverse engineer
anything proves this. Mathematicians who are losing their minds over the vast array of mathematical
proofs from OpenAI also confirm this. What matters now is your taste , your judgment, and your
ability to design unique systems with unique properties. So, before we get into the architecture of
this robust news agent that looks for news that is truly worth your attention. You see we're getting
a lot of news about the Gemini 4 Argon release. This is fresh hot news coming in right now. And my
agent pulled it out for me. I didn't have to look for it. But before we dive into the architecture,
I just want to talk about how I applied my taste and my experience to create what I built here ?
Mentally, I divide new information into three categories: hype, facts, and signal. Hype usually
means excessive attention, and the growth of a topic is due to unfounded excitement, as the topic
itself excites or attracts attention. So , this is hype. Next we have the facts. And the facts are
objectively true. This is much closer to what I call a signal, but it's important to distinguish a
signal from a fact, because not all facts are useful information that can be acted upon. For
example, OpenAI released that huge set of mathematical proofs. Can you, as an engineer, really do
anything about it? Not quite, but it's still impressive. This is still a fact of the matter. A new
wave of mathematics is coming, which will likely open up new possibilities in the future for you,
for me, and for the whole world. Although it is a fact. This is not a signal at this time . And then
there is a signal. A signal is something you can actually act on. For example, Gemini 4 Argon is a
new language model. This is an advanced level. You and I can use it right now. It was announced a
week or so ago, but had just been deployed at the time of filming. And now this is real information
that you and I can act on. This is how I like to separate information in the age of AI , to filter
out the noise. So, thanks to this applied taste, or prudence, I can build an architecture that will
help me do this. And of course, you see the end result here, but I want to explain to you why
software development is still so important, and why having your own opinion and vision for the
product still matters. In fact, it's more important than ever, as everyone is now copying, reverse
engineering, and sculpting everything they can think of. What does the architecture of this solution
look like? Because now we have a goal, now we have a specific idea of what the result should look
like . Now we can go deeper and answer, for example, what is architecture? So, the system
architecture looks like this. This is the entire system. We have a Cron that runs our API, and our
API is our new Pi Durable Agent. We went into detail about Pi Durable Agent in our video last week.
It attracts a lot of attention, and for good reason. I think many engineers are starting to
understand the concept of proactive agents. This is very important. I have to talk about it again,
week after week. This is a signal of high importance. Pi Durable allows us to create long-lasting
tasks. All of this is run through the API . So everything is isolated. And again, this is my Mac
mini device. I can deploy this anywhere . Actually, I already did that. If we go back, you'll see
that this is working on a local URL, but this instance is running in the exe.dev sandbox. As you can
see, this one focuses on muse. These are different sets of information. He asks me questions. The
system prompts me. This is what is called a two-way cueing system. I can give him requests, he gives
me requests, and he creates his own unique feed that is completely separate from my feed on the M4,
which is more customized. So you see I'm testing on my M4 and in the exe.dev sandbox. So , again,
disconnected customers are a major theme here with long-term agents. And this thing will just keep
working, as you can see here. And as you saw, we have a terminal user interface. We can access it
through the CLI or through a browser. So, that's the whole system. This is a client-server
application where we have separated several moving parts. So what does it look like? It's built in
layers. So, we have SQLite databases. We have Pi Durable. Congratulations Mario and Armin. Then we
have a long-term agent. This is its own implementation, which is then exposed via the API. We also
have Jev, which does a lot of classification, filtering, and ranking at very low prices. And then we
have the SDK itself, which is used by our browser, TUI, cron, and CLI. We are building an
architecture here that can be redeployed for many different use cases in a proactive, agent-
oriented way. That's the idea. Every time I sit down to build something, it's not just about the
object itself. It's about how it's built. It's about the architecture around it. In the age of
artificial intelligence, there is increasing fear, uncertainty, and doubt. More than ever before,
they say that code generation is already solved. People say that mathematics is that software
development is solved. I completely disagree with this. We will still need great people working
behind the keyboard to get the right results, use the right architecture, ask questions, and guide
language models. Obviously, there are levels to this. That's what we always focus on here at the
end-to-end channel Dan, but, you know, don't lose faith in your engineering skills. You've been
doing this for years. Many of you are in development, just like me. I have been involved in
engineering for over 15 years. And now agents have appeared on the scene. This is a new tool. That's
all he is. Use it as a new tool. Don't let it scare you to death and keep you from doing real
things, because you can do more now than ever if you use the right tools. So you see here that we're
getting some new data. This thing runs every minute, so it pulls up a lot of information. But let 's
get back to architecture. It is built in levels, and this opens up this type of system. Here's how
it works. This is the workflow of an AI developer. At this top level of the new scan, we have a task
that is being executed. We collect, filter, remove duplicates, and then rank. Then we get N
candidates and our long-lived agent decides what to display based on the ratings it receives. So,
this is architecture. Here's how it works. And we use Jev at almost every step of this process. This
is a great way to classify large amounts of text in many different ways. And Jev, of course, as you
know, costs a pretty penny. He is extremely reliable . He is very fast. Create your own if you want.
I save a ton of time just by using the ready-made Jev. This is a great universal classifier. But you
see, this is a very powerful way to process large amounts of information with a time of less than
half a second per query. You see how we use it here. Is this news relevant? Is this a duplicate? Is
this the same story? If you can't make a hash , this is a great way to replace hashing. Of course,
you should first make a hash of the content. Then, of course, you know, the claim research. Is this
actually a fact? We can combine many sources and determine if there are any matches between them.
And then we move on to the actual presentation. The main idea, the meta-lesson, the meta- idea of
​​what I'm showing you here is this . We want to move from “in the loop” to “alongside the loop” and
to “out of the loop.” This is a major task for agent engineers as it is an indicator of your skill.
It's not about sitting in a terminal and constantly typing queries. You've heard this from me a
million times. The real advantage now is the transition from "in" to " near" and "out." And this is
a direct indicator of your agent engineering skill. Because what does that mean? This means you have
more autonomous systems constantly working for you, doing real work. Of course, you understand that
the tokens you use should be useful. The code you write and everything that works should be
beneficial. When you do that, when you make that transition—and this is the key—this is what
increasing your skill in agent engineering looks like. These are more workflows being done for you
on your behalf all the time, 24/7. This is a new mental model that I use and recommend to engineers
: in the loop, next to the loop, and then completely out of the loop. And I hope you see how this
system is a direct embodiment of that approach. First you are inside, then next to it, and then
outside it. Let me tell you about some of the actual functions of a long-acting news agent. Let's
move from engineering and architecture to a practical product . So, what are the features of this
tool? One key thing that everyone should be doing in their software right now is creating a data
flywheel. It's about creating a feedback loop between user input and how your code, along with
agents, uses that feedback to improve the product. News, information gathering, and noise filtering
are a great example of this. There's a reason why I'm focusing on this and improving my agent
engineering using this particular case. Because now I can go in and vote "for" or "against"
something. This is real information. This is a real signal and a fact that interests me. First, I
can just give a "thumbs up" and support the fact that this model release took place. Of course, if I
click here, the full link will open and we can read it and go into detail. We see the assessment
here being done on a "trust me, bro" basis, and I'm sure the original post is much more detailed. If
we look at the official Google DeepMind release that came out 35 minutes ago, we can dig deeper and
see the latest news about this release. I'm shooting this at the perfect moment. Our Pro Activation
feature picked up on this and now populates the news feed with this information. This is just
fantastic. We'll see if this model offers anything unique, but it's a signal that interests me. You
see, our classifier Jev confirmed, "Yes, this is mostly a useful signal. There's a lot of facts
here. This is a new model release." There is nothing to argue about here. And also a bit of hype,
which is quite fair: 66 hype points out of 100, because these model developers always have to
advertise their release. So, you know, it's completely logical. This is one of the key features: I
can like and reinforce to the ranking algorithms that it is important. Let me do this. I'll pass it
on and say: increase the weight of Gemini. If such a keyword does not exist, add it. So, I will
speak directly to my agent. I will queue this message. It's finishing scanning, so my message should
be here in a moment. We are checking. That's it. Good. And here is my message. I can quickly refer
to this card. Increase Gemini weight. If it does n't exist, add a keyword for it. It looks like a
task is being queued here. Done. It reads my preferences files. That's all the settings. So here in
the settings you see all the keywords I focus on and the links that our system typically uses. All
of this is available here for customization and personalization. Receiving information is about
giving it weight. What interests you most? The system allows me to weight, increase or decrease the
signal for different things. You see my agent edited that keyword. He raised the existing topic
score of the Gemini keyword from 1.2 to 1.3. So in all subsequent runs, it will know that this is an
important keyword that I am personally interested in. So what does this app actually do, right? This
is a high- level news feed, curated to my taste, based on a feedback loop between me and my stable
agents, specifically my stable agent architecture. So, you see, we got one new piece of news. And we
see this: banking supervisors are tightening their oversight of AI. This is a real signal, a certain
fact. If I want, I can get rid of this. Maybe there is some important information here. I'll just
hit " dislike" and remove it from my stream. But this is a really important feature. I can
arbitrarily amplify or attenuate the signal of what is important. Your signal, what you care about,
needs to be fine- tuned. You see a bunch of things I mentioned here. All of these , you know, if you
follow the channel, are obvious themes and keywords that I often focus on. We also have links, news
sources. I'm just starting to tweak and adjust the weights of my current pages. Greetings to Hacker
News, Latent Space, Pi, Cloud Code, Anthropic Codex, OpenAI, Simon Willison. And all this works
thanks to an agent who has a unique set of tools. So, this is important for many engineers who are
stuck in the engineering world. You should create products with agents that have unique actions.
They should be able to do unique things that make your product stand out. This is a long-lasting
news agent. All it does is not read files, it does not change code. It has special tools for
working, filtering, and selecting news. So we have: news review, candidate list, item reading, web
search, URL scanning, item research, Jev classification. Big thanks to Jev and the Type Safe team.
Presenting news, timeline, requesting preferences, and so on. All of these are custom- designed
tools that I created using an agent in a loop to run the system. I build a system that builds a
system. That's why you enter the cycle. You are working on a system that will work for you,
requiring less of your attention. You want to be close to or outside of the loop, spending less time
being in the loop itself. This is a big meta-topic. So we have a great set of tools, and we've got
two new news blocks that just came out. Two nice new posts from Hacker News. And you see the keyword
on the left. We have agents for programming and agent engineering. Looks great. And the agent will
continue to work. This tick fires every minute . It will search for a maximum of seven cards. He
will rank them using Jev. So you see, this system is very, very powerful. This is a great
application. This long-lasting agent, I specifically use Pi Durable, as I mentioned in last week's
video. If you want to know more about their specific implementation , which I use " under the hood".
Special thanks to Agent Pi, my favorite open source tool for agent programming. Because you know
what? I am in control of the situation. I can customize and expand it however I want. The same
applies to their implementation of durable agents. And this is a new mental shift that I think
resilient agents are discovering. They allow you to create proactive agents that actually provide
that intermediate step for you. This makes it easier to move from working "in the loop" to working "
out of the loop," which is the main idea behind the third- phase agent engineering product I'm
currently building for experienced engineers who use agents every day. There is a link to this in
the description. Pre- registration is now available. Don't miss this, because the next leap to
working "out of the loop" is a truly progressive, dare I say, exponential opportunity, an leap in
your engineering capabilities. As you can see, there are already hints of this, you just need to
understand and master agent engineering "near the loop". First you are in the loop, then you are
close to the loop, spending less time, and then you are completely out of the loop. And at every
level, your ability to design—it's not just "vibes," it's not just random actions —your ability to
agentically design a system becomes an increasingly higher requirement for creating something useful
that can work without you. The same for work " near the cycle". So this is a new mental structure, a
new mental model that I recommend to engineers, and it's the way forward because it will provide you
with the greatest leverage, but you have to make this transition: in the loop, near it, outside of
it. The main idea here is that persistent agents are powerful. This persistent news agent and last
week's incident response agent are both very concrete examples of what it looks like to build an
agent system in a real way with concrete results that work for you without your involvement. So you
can see that the system will just keep running. We have all the executed processes and all the
traces that we can refer to at any time. We have a great set of settings with weighted keywords that
we can vote for or against. This persistent agent runs on my M4, in my iec.dev cloud sandbox. Great,
we got a nice, well- aimed message. I will be tweaking and improving this algorithm. You will find a
link to this persistent news agent system in the description. And the whole point here is to help
you accelerate the transition between “in the loop”, “near the loop” and “out of the loop”. So take
it , customize it, and adapt it to your needs. I'm not going to give you my settings. You will have
to choose your own parameters. So feel free to take a screenshot, try implementing this into the
system however you want, with the settings I'm experimenting with, but we've made quite a few
improvements here. I am very pleased with the early implementations of this project. I will continue
to develop this further. Again, link in the description. You need to think about how to create
agents that work for you without your involvement. Proactive agents don't wait for your work. They
work for you and then wait. On the channel, we are constantly moving towards agent engineering
outside the loop. If you haven't already, be sure to subscribe to the Phase 3 Agent Engineering
product I'm currently building. This is a practical course for mid- to senior-level agency engineers
working at the edge of their capabilities. Here we focus exclusively on agent-based engineering of
the third phase outside the cycle. All participants in the second phase of the Tactical Agent Coding
course will receive a discount. So, if you're interested, check it out. This is the second phase of
agent coding. Here we will focus purely on the next phase, the next massive leap. Pre- registration
by email is now available. Pre-sale will begin in a few weeks . And at the end of November, it will
be time for the launch. The time to act will come. I can't wait to share this with you. Link in the
description. Subscribe. The next leap will be colossal, because once your off-cycle system starts
producing results and working for you, it won't stop. And trusted agents are a key step in this
direction . In IA3 we will go much further. I left a link to a reliable news agent in the
description. Test it, adapt it, customize it, add more API providers and links to filter out all the
junk coming to you in the AI ​​era and leave only the most important. As you can see, I'm getting a
good set of information, but there's still a lot that can be improved and adjusted. Costs have
remained almost unchanged. I keep a close eye on the tokenomics of the system so as not to go
bankrupt while creating value. Jeff, low-cost language models like Luna and Haiku 5.5 will play a
key role in this, as will other models like Deep Seek V 4.1 Flash. I strongly recommend that you
start transitioning from working in the loop to working near and outside the loop. You can see that
my terminal client is still fully synchronized. We can tell what the last entry you added was, and
it will be fully synchronized with the browser. It is currently in the queue until the scan is
complete. That's all. What was the last entry you added? We received a new post from Anthropic
stating that the number of code merges has increased almost tenfold since May. This was correctly
classified as hype. A little bit of facts, a little bit of signal, but mostly hype. I completely
agree with this . I'm giving this a like. The models continue to work. If you want to learn more
about productive agents , follow the link in the description to last week's video where we used
PyDurable to create an incident response agent. Productive agents are the future of engineering. You
need agents that run in the background and wait for your feedback, creating a data flywheel for both
you and your product users. I'm building more and more of these agents across my stacks, across
devices, in the cloud, and in products, because the signal here is strong. The signal here is rich.
I recommend you do the same. Be sure to subscribe to the third phase product if you haven't already
, and follow the signal. If you watched to the end, let the YouTube algorithm know that this is a
signal that you are interested. You know where to find me every Monday. Stay focused and keep
building .
