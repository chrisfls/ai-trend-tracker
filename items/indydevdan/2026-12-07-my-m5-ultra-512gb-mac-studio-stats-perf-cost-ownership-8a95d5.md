# My M5 Ultra 512GB Mac Studio STATS: Perf, Cost, OWNERSHIP

- source: IndyDevDan (indydevdan)
- url: https://www.youtube.com/watch?v=NiFJ-ooQJIo
- published: 2026-12-07
- kind: video

## Description

I spent $26,000 on an M5 Ultra 512GB Mac Studio and the token math says I'm COOKED. 28 years to pay it back with one agent. So why am I buying ANOTHER one? Because ZDR is a promise. It is not ownership.

🔥 Every prompt you send to a model provider ships your business IP, your proprietary algos, your home lab, and your private life to someone else's server. Local AI ends that. This is the beginning of owning your intelligence.

✅ LEVEL UP YOUR ENGINEERING
• Infinite Agentic Engineering: https://agenticengineer.com/infinite-agentic-engineering?y=NiFJ-ooQJIo
• Tiny Software Factories: https://agenticengineer.com/infinite-agentic-engineering?y=NiFJ-ooQJIo

🎥 VIDEO RESOURCES
• 2027 Predictions For Engineers: https://youtu.be/qZ2tkItN5Us
• oMLX: https://omlx.ai/
• My Local LLMs (Deepseek): https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp
• My Local LLMs (Qwen3.8-Flash-Next): https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ4e-mtp
• My Local LLMs (Qwen4-35b-A3B): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
• My Local Decision Model (clef-flash-4bit): https://huggingface.co/mlx-community/clef-flash-4bit

⚡ PERFORMANCE: 512GB unified memory, 80 GPU cores, 36 CPU cores, 8TB SSD. On Qwen 3.8 27B MLX, the M5 Ultra Mac Studio prefills 2.5x faster than my M5 Max MacBook Pro. But raw tokens per second is NOT where this machine wins. The real Mac Studio M5 Ultra benchmarks story is context and agent count: 10 local AI coding agents in parallel, each pushing a 250K context window. That's 2.5 million tokens in flight on one desk. Qwen 3.8 Flash Next hits 180 tokens per second live, DeepSeek V4.1 Flash becomes my workhorse model, Inkling 2 Mini runs at 98 tokens per second, and the clef-flash-4bit decision model fires 100 calls in 4.1 seconds.

💰 COST: Electricity is basically the only running cost now. Roughly $4/month idle, about $17/month running one model 24/7, and around $45/month maxed out. The opportunity cost is the painful part: $26K buys 1.6B Fable tokens, 3.2B Claude Opus 5.5 tokens, or 293B hosted Qwen 3.8 Flash Next tokens. To pay this off I need 143B DeepSeek tokens. One agent: 28 years. Ten agents running around the clock: 4.3 years. On raw token math alone, this is NOT a good enough reason to buy. BTW, I filmed this ONE DAY before qwen4-35b-A3B came out, subscribe so you don't miss my performance benchmark on the m5 mac studio.

🧱 THE LIMITS: You really get about 480GB to play with, so you can't load Flash Next and DeepSeek at the same time, and 25+ agent swarms won't fit. Open-weight LLMs still trail frontier labs by roughly 2x on intelligence. I still use frontier models for the hardest work. Local does not replace them.

🔐 OWNERSHIP: This is what the cost calculators aren't pricing in. Where are my traces? In a Pi coding agent sessions file and on my oMLX inference server, on hardware I own. My own DeepSeek, my own Qwen 3.8 and Qwen 4, my own decision models. Free tokens on my own Apple Silicon. Every week more of my private, proprietary work moves onto my devices.

🏭 I'm running all of this through Ultra Compute, a tiny software factory (tsf) with a near loop agent that operates my whole Mac fleet on my behalf: prompting models across devices, benchmarking, scaling agents up and down. The theme for 2027 is scale. Stop working in the loop. Move near the loop, then out the loop.

🚀 My bet: by the end of 2027 we get Opus 5.5 level intelligence on local prosumer hardware. When that lands, I'll have the compute ready.

Am I cooked? Absolutely not. I'm free. Own your AI.

Stay focused and keep building.
IndyDevDan

📖 Chapters
00:00 M5 Ultra 512GB Mac Studio Unboxing
03:04 The Power of the M5 Ultra Mac Studio
08:45 Local Compute Factory (Tiny Software Factories)
21:11 The Limits of the M5 Ultra Mac Studio
23:15 Local Tokens vs API Tokens
26:59 Why Own Local Intelligence?

#localai #macstudio #agenticengineering

## Transcript

What's up engineers? Indie Dev Dan here. I'm finally free. Within 10 minutes of release, I had a
near loop agent purchase the M5 Ultra Mac Studio. And guess what it cost me? It cost $26,000. In
this video, I'll explain why I made this insane purchase by focusing on the only three things that
matter for your local intelligence, performance, cost, ownership. How does it perform? What's the
opportunity cost of 26k in API tokens? And why is owning your models, your intelligence so
important? Ultimately, we'll sum it up and I'll answer, am I cooked for buying this? We run the
numbers. I'll explain the electricity costs. I'll explain how many tokens I need to spend to make
this device worth it and what the payback period is. And then we'll upload the whole thing and talk
about ownership because the value of ownership is not being priced in by most people doing the cost
calculations on local compute. You'll see how the M5 Ultra Mac Studio performs against my M5 MacBook
Pro and my other devices. And you'll see this on my new Ultra Compute Tiny Software Factory where I
'm tracking, monitoring, and understanding my local compute that I have across my devices. You can
see I have the M5 Ultra, my two MacBook Pros, and of course my two Minis where I have agents
operating around the clock in near loop systems and of course out loop systems. I have agents,
operating agents, agents building agents. In this video, I really want to to you, the engineer, why
owning your intelligence is so important and why I'm probably going to purchase another M5 Ultra Max
Studio. So before we dive into the Ultra Compute Factory, my Tiny Software Factory where I monitor
and manage my devices, let's walk through the bare metal stats of this device because it's extremely
powerful. Here's the road map. Three things matter here. It's performance, it's cost, it's
ownership. Let's first grok the device. So this is the M5 Max Studio. I purchased the 512 GB unified
memory version. This thing has 80 GPU cores. It has 36 CPU cores. I got the 8 TB SSD storage
version, of course, so I can store the large models and many different variants of models I'll be
working with. And this thing costs, as mentioned, about $26,000. And the question is, is it worth
it? What is the performance? What's the power of this model? What can a 512 Max Studio do on your
desk? Let's find out. So we'll start with everyone's favorite classic timeless model, Quinn 3.8 27
billion. And here's what it looks like across my devices. This is reading the prompt. This is
prefill. So you can see here the M5 Ultra Max Studio comes in at 2.5 times faster than my M5 Max
MacBook Pro. This means you can fire larger and larger prompts and it will actually load and process
it, which leads you to the next step, which is the time it's going to take you to get your first
token. Across all my devices here, M4, my M6 Max Mini, this thing is blowing the previous devices
out of the water. It's built for this. Time to first token on a 23K token prompt is quite fast. So
what does the speed look like? Okay, so this is decode. This is the famous measure of tokens per
second. Here's again, Quinn 3.8 27 billion for bit on my M6 Max Mini. Here it is on the M4 Max
MacBook Pro, the M5 Max MacBook Pro, and of course, M5 Ultra. You can see with every generation,
with every gigabyte of RAM and CPU and GPU, this thing gets faster and faster. This is an
improvement over the previous generations. Not a huge jump, but you'll see here the model you're
going to use really matters. So, 27 billion, again, end-to-end, this is wall clock time. This is the
thing that really matters when you're writing prompts, when you're using agents on your local
compute. What does the real speed look like? I'm going to jump ahead here. Here is the final
runtime. Initially, this improvement looks kind of mid here because we're only up 6 seconds on the
M5 Max MacBook Pro. You might think that this would be larger, but the real gains are coming. You'll
see them in a second here. Here's Flash Next. So, this is where we start to get into the realm of
things only your M5 Ultra Max Studio can do. And by the way, just to make it super clear, I'm not
sponsored by Apple. Apple doesn't send me anything for free. I purchased all this myself, okay?
We've upscaled our model to the Qwen 3.8 Flash Next model. So, there's a multi-token prediction
model, and this thing is blazingly fast. I was really, really impressed with this model. It was made
to run fast on local hardware. This is a 6K prompt in, 300 tokens out, true wall clock time, 3
seconds. This is fast. And this is something that all the previous models cannot do because the
model is just too large. I think this one comes in at 112 billion parameters or something like that.
So, that's a fast one. And then we have just raw speed. So, what if you use something really small?
What if you need like a quick, small summarizer model? You can use a Qwen 3.5 4 billion 4 bit. And
this is how insanely fast this thing is. This is 170 tokens per second, but you can see here this is
a great model to run on all devices. So, just want to show you like the comparison really matters
here. It's about 1.4x faster. Again, this is a kind of mid result, but we're still building up to
it. What about Inkling 2 Mini, an actually viable US model? Let's go ahead and take a look at this
thing. It is insanely fast. This is a great model for local intelligence. And you can see across the
devices where this thing comes in. 2.4 seconds pre-fill, 3.1 second decode, coming in at 98 tokens
per second. So again, really really good, but not that substantial over the M5. So where does the
advantage really come in? And it's, as you know, in two dimensions. It's the context window and then
it's the number of agents you can actually run on the device. First off, two agents against Quinn.
You can see how this breaks down very very quickly. My M5 MacBook Pro crapped itself here for some
reason, probably because I was using it. You can see here the M4 with nothing else running ran two
agents at 160k tokens before it crapped itself. And of course, M5 Ultra had no problem at all
running two agents. Now, two agents is nothing. You and I often times were running, you know, five,
10. If you're using swarms, you're doing 20, 50, hundreds of agents. How far can we actually push
this device up? How many agents can we run? So I did a more legitimate test and a more fair test. So
this is all on the Mac Studio now. So now we're running multiple prompts. We're using real agentic
coding use cases where we're firing off prompts after prompts in the loop. And you can see here two
agents, three agents, five agents, 10 agents run on this device up to about 240k. And this is
running in parallel. This is all on the Mac Studio Quinn 3.7. This thing is scaling these agents and
then only gets better from here. Let's push it even further. Let's use that larger Quinn 3.8 Flash
Next model. That's some 100 billion parameter model. What does that look like here? These results
are incredible. So again, these are 10 agents going up to that 250k context window in parallel. And
I'll show you this in a second. These are all real benchmarks that I ran. So it ran all of these
successfully. And that's, you know, 2.5 million tokens in parallel. This is what you want to see.
This is what this device is all about. And let's push it even further. What is the most powerful
model you can run on this as of right now, end of 2026? It is the DeepSeek V4.1 1017 variant with
multi-token predictions enabled. Okay, so check this out. This is the result you want to see. So
this is 10 agents in parallel running up to that 250k context window limit. As you can see, it
completely filled up the token window there. I have additional benchmarks, additional tests coming
to push this to that 1 million mark. Like, subscribe, all that. I'm still doing preliminary tests on
this thing. I just unboxed it yesterday. So far, results are looking incredible. So we can do a lot
with this. This is where the value of the M5 Ultramax Studio really comes in. It's in scaling your
local intelligence that you own. That's what this is really about. And we can power it up to a
really incredible level. DeepSeek 4.1 Flash is a viable workhorse level model. So next, we'll talk
about power and we'll talk about the true costs of running this thing. But I want to take a second
here. I want to show you a couple of actual executions against the device here. And so we'll start
with a single agent. In my Tiny Software Factory, I am tracking all the stats as you can see coming
out of my Mac fleet. I've got 92 CPU, 182 GPU cores, 800 GB of memory across all my devices. Of
course, not unified yet. I'm just getting this set up. There's a lot of awesome cross-device
inference stuff we can set up. Right now, we're just setting up the essentials. You can see we're
using about 40 W of power and that comes out to roughly 0.5 cents an hour. So, you know, to be
clear, that's about $4 per month at this power draw. Let's go ahead and run a model. Let's click
into our M5 Ultra and now I'm going to crack open a terminal here. I'm going to use Just File. I'm
going to boot up an in-loop agent here and I want my raw agent. This is my local agent harness that
I built. And what I want to show you here is like how the device really kicks up when it's in use.
Okay, so let me hop back here. Okay, so we'll run LS here. There we go. You can see this thing is
running blazingly fast, coming in at 180 tokens per second. This is the Quinn 3.8 Flash Next 4-bit
quant running multi-token prediction. And you can see every time I fire this up, the M5 Ultra Studio
is active. What just commands do we have? Show in tree format. So this is one of the models I've
been really impressed with. The Quinn 3.8 Flash Next is a fantastic model. It runs super fast and
it's a lot more powerful I thought it was going to be. There we go. There's the output of all my
just-file commands in a nested form. And you can see, you know, the M5 maxes out its GPU. All 80
GPUs fire up when this model is executing. I'll say what agents are in the tiny software factory. So
while this runs, you can really see, right? My power goes up 200 W here and the GPU goes up. The M5
Ultra Studio maxes out at I think 350 W, but you can always see like it just drops right back down
after use. And so far, you know, with all my usage, I've had it get hot, but it doesn't overheat. I
have had my M5 Max and my M4 overheat all the time. You can see that my M5, my device I'm operating
on right now, runs a lot hotter consistently. Obviously, I'm doing a lot more on this device. I'm
operating it. I'm switching UIs. I'm putting the CPU and the GPU to work, whereas the M5 Ultra
usually it's just the GPU that crunches and gets aggressively used up. This is really powerful,
right? And so you can see, you know, here are all the members of this tiny software factory that
operates my Ultra Compute Factory. Let's really put this thing to work. Let's go to our performance
agent. And as you can see, I was running some previous benchmarks here. Let's go ahead and uh reset
to the 4B everywhere. So here you can see I'm running the Quinn 3.5 billion across all my devices.
Let's go ahead and prompt this. I have a near-loop agent to help me operate this. We'll run this
prompt here. Prompt 4B everywhere with exactly this. So I'm having this agent operate all my devices
on my behalf. We're going to write a word frequency function in Python. It's going to be relatively
simple. So there's going to be a task we're going to deploy across all of our devices in parallel.
And so there's prefill, then there's decode, there's our tokens per second. This is the Quinn 3.5
coming in. This is the 4 billion parameter MLX 4-bit model. And this thing runs super super fast as
you can imagine because it's really really tiny. But you can see here uh the performance is exactly
what you would expect. We have the M11 Ultra coming in first place, Mac Mini coming in last place,
and then all my other devices coming in in the middle there. This is the benchmarking system I'm
building to really understand these models across devices. You know, you can see I have decision
models. We'll run that in a second. Let's go ahead and scale this up a little bit. We can have our
near loop agent do this work for us. I'm going to say set thinking to medium. And then I'm going to
re-sort the board by first token and then prompt the fleet with this exactly. It's just a simple
question. There we go. Thinking set to medium. And now we're re-prompting each agent. You can see
the M5 Ultra Studio completed. M5 Max MacBook Pro, this device next. And then I have my M4 Max
MacBook Pro behind us. So let's hop over to our Studio Trio fleet. And this is a session where I
have only the Max Studio running Quinn 3.5. I'm going to paste this in. I'm going to switch every
model to Quinn 3.8 27 billion, medium thinking. And then we're going to add our M5 MacBook Pro and
our M4 MacBook Pro and then run this prompt in Python. We're going to fire that off. So I have an
agent that's helping me here working on understanding the system. And I feel like this is like a big
theme in all of engineering work right now. Whatever you're doing, create an architecture, use a
system that allows you to add one more layer of agent on top of it so that you can operate that
system and ideally operate the system in a way that you can step away. This is what near loop
agentic coding, near loop agentic engineering really is. And then you can pop in when you need to
and then you can step away when you don't need to be there. So you can see here multiple agents
running. This is a more interesting benchmark because I'm running three models on the Ultra Studio
and just one on my MacBooks. You can see here tokens per second coming in. They're all running at
roughly the same speed. Even with three models running, the tokens per second on my Ultra Studio is
still faster. And so this is where that real advantage of the Max Studio is coming in. Awesome. We
can see tokens per second and we can see the variance in these models. And we can always just click
into this and see exactly what every agent did. We had our near loop agent prompt in LRU cache
class, get put capacity, five assertion tests, Python 3. There it is. It's been built. There's the
directory. These are all real running agents on the devices. You can see the stats there. Very, very
powerful. And this is what I'm doing to understand how far you can really push this. And we're going
to really push this device here. I'm going to say add seven new Quinn 3.8 Next Flash agents on the
M5 Ultra Studio, boot them, clear sessions, push everything to the highest thinking level, and
rerun. All my effort, all of my actions are multiplied by this neural agent who's operating
everything for me. It has agentic access parity. It can do all this work on my behalf. It can
operate the UI for me. And, you know, many engineers that have been watching the channel, you
understand this is a tiny software factory. It's a neural loop system that's made to be customized
to solve a specific problem. You can see here I'm applying the tiny software factory architecture to
the problem of managing my Mac fleet. You can see here the Ultra Studio is doing insane amounts of
work here. And also, you know, Quinn 3.8 Flash Next, really, really incredible model running on
device. As you'll see in a second, I would be using DeepSeek here, but there's a problem with the
RAM as, you know, we'll discuss in a second. We'll move back to the headline stats. But I just
wanted to share this with you cuz like this is really, really powerful. We have the M5 Ultra, you
know, running what is this now? 10 agents or 12 agents in parallel. You can definitely see it's
taking longer to generate these results. And here we really start pushing up against the limits of
the M5 Max Studio. Some of these models need to take turns in their execution. If we look at the
performance of the device as it's running all these computations, we can see that it is heavily
maxed out and it's doing near the max power draw I've been able to push it to so far. I'm sure there
are some settings I can do to push it even further. But yeah, I just want to showcase this is really
cool. We have the Ultra Studio working. It always maxes out. You can see the heat going up. You can
see the power. So you can really clearly see the device is working, the device is operating. And now
the agents start taking turns. The Mac devices have finished because they're only running their one
model. This is where we're really pushing the Max Studio to its limits. We're running 10 11 agents
on the Max Studio itself. And you can see that in the device usage. The Mac devices are already
starting to calm down here. Very nice. So all of our models have switched back to ready. And there
goes the device is now relaxing. Just like that, all those executions are completed. One more
interesting thing to show here is how well you can run and how many decision models you can run.
Let's run our decision model everywhere fleet. So this is the Clef Flash 4-bit that's running across
all devices. You can see a previous test we ran there. Let's have our near loop agent run this
prompt. Decision, model everywhere, and we'll run this. Which team should this ticket own? Checkout
returns a 502 since last deploy. Payments fail for every customer in the EU, and you can see we're
listing options. This is going to get fed into local decision models running on our devices. Let's
see what device is fastest. You'll be able to tell very quickly which device is the fastest. M5
Ultra that took 74 milliseconds. That's very powerful. Interestingly here, M6 Mac Mini was really,
really fast there. Let's scale this up. I'll say rerun that 100 times. This is really the value of
the decision models is that you can rerun them a ton of times. So, there it goes. M5 Mac Studio
already complete. M5 Mac MacBook Pro, there we go. And then the other devices much, much, much
slower. That was 100 calls to the decision model. The slowest execution there was 74 milliseconds.
So, that ran 100 decision model calls in 4.1 seconds. So, very, very fast, very, very powerful. This
is how I'm comparing and testing, understanding what all these devices can do and what models I can
deploy and how I can benchmark them against each other. And so, performance here is pretty good. You
know, a lot of that is model dependent, but what really matters here is what does this thing cost?
Here's what it looks like power drawing nothing. Let's compare this to existing Mac devices. M4 Max
MacBook Pro costs 6.5 W of power just sitting there doing nothing. Ultra Studio is also really,
really cheap sitting there doing nothing. But the real price comes when you run it. And even when
you run this thing, one model running 24/7 at 16 cents per kilowatt hour, it's about $17 a month.
And if you have the thing maxed out, which I haven't even gotten close to this 300 W number, this
pushes you up to $45 per month in electricity costs alone, which is really the only cost now. So,
this is good, but as you'll see, there's another bottleneck that prevents getting the full value out
of this model. As you saw, another great part about these devices is that they can run these
classifier and decision models. They run these ultra, ultra fast. You know, clef flash four bit runs
in 73 milliseconds. So, there's a whole bunch of new work that can happen on your local hardware
with these decision models at literally light speed. And the thing that really matters here just
like for language model prompts is how many input tokens can you pass in? There's the M4, there's
the M6 Mini, there's the M5 Max MacBook Pro, and here is the Max Studio. Okay, so this is really,
really, really good. It only takes 2.4 seconds at 16K tokens of input. And you can see, you know,
the other devices are much, much worse. So, this is cool. I think decision models are a huge
untapped landscape. I'm going to be running a lot of these on this device. So, I wanted to show you
what you could do with something like Clef Flash 4-bit on the M5 Ultra Max Studio. And when we talk
about speed, I think this is important. It's not that important, but it's really cool to understand
what's the fastest possible model that you can run. There are other faster ones, but once you get to
that 4 billion parameter model, they just turn into idiot models that can only do the smallest of
things. That being said, this thing runs incredibly quickly with the small model sizes. The model
I've been the most impressed with while keeping intelligence is the Qwen 3.8 Flash Next model. And
you can see this when you compare speed and performance side by side. It becomes very, very
compelling. You have the legendary Qwen 3.8 27 billion. You of course have DeepSeek 4.1 Flash. This
is going to be my primary workhorse model. There's also the Huawei 4 Flash. And then of course,
there's the Fast 3.5 4 billion and other small models. GLM 5.3 Flash also runs on the 512 Max
Studio, but the real winner here is this insane Qwen 3.8 Flash Next model. It runs at really, really
great performance and it runs extraordinarily fast. And as you saw, you can parallelize it and run a
ton of agents with this model. So, the big thing to understand about the Max Studio is that you
really only have 480 gigabytes of unified memory to play with. It's not 512 because you have other
going on on the device. How you slice that really matters. So, for example, you can put Flash Next
on there, you can put Clef, you can put 27 billion on there, and then you have a bunch of room for
context and for other stuff you want to do on the RAM. You can put a bunch of small models, Inkling,
Gemma, Cleft, so on and so forth, or you can put large, powerful models. These are the ones that
really matter that you're going to want to run. But then you always have to take into account what's
left for your agents. So if you loaded all of these models, GLM 5.3 Flash, Y4 Flash, and Flash Next,
you'd be limited in space for the context your agents can load, and therefore the number of agents
you can fire up. And then of course, you know, there are your really large models like DeepSeek 4.1
Flash. This is the thing to really pay attention to and to watch. Really impressively, DeepSeek V
4.1 Flash has been optimized so well that you can fit a lot in the remaining context window. In
addition to Win 3.8 Flash Next, DeepSeek is going to be the primary model I use on this device for
now. So the M5 Next studio is incredible, but there are of course limits, and there are of course
trade-offs. What can't this thing do? And what's the reason for not purchasing one of these devices?
When you look across previous Mac devices, uh you're not going to get a huge tokens per second
improvement for something like Quinn 3.8. That's not really where this thing sits, you know,
especially when you consider the cost. The decode and prefill don't increase that much. So a
significant improvement, but that's not what this is really about. As I mentioned, you know, you
have to make sure you can fit everything. This means that you can't put something like Flash Next
and DeepSeek and load it at the same time. It also means you can't really run, depending on the
model you've booted, a large agent swarm. So 15 plus and really, you know, I start looking at swarms
around the 25 agent size. You can't really run that on this device. It's going to get you close, and
this is really model dependent. And of course, this does not replace frontier models. So I am by no
means not using state-of-the-art models from the labs anymore, and that's not what this is. As you
know, we can only run models at a certain intelligence level. The very, very best intelligence for a
lot of the local devices is Inkling Too Many. Okay, there's a really great US model, but then once
you start touching that M5 Ultra Max studio, and comment down below if I'm missing other more
powerful models that run on the 128 devices. But as far as tell, the Inklings 2 Mini is a really,
really incredible model that runs on these devices and fits very well. But as soon as you hit that
M5 Ultra, according to Artificial Analysis Intelligence Index, the Ultra-Max Studio pushes you up to
the DeepSeek V4.1 Flash level, which is a huge jump over the previous generation intelligence. But
as you know, you know, Neo Lab and Frontier Labs intelligence is far above what you can do with
local hardware. Far above. This is a con, obviously, but that being said, you can still do a ton
with this level of intelligence. The Frontier Labs still have a 2X intelligence gap over the best
local model you can put on 512 RAM. So this isn't a huge surprise, but intelligence is obviously
still a limitation even when you jump up to the Max Studio with 512 GB of unified RAM. So let's talk
about payback now. This thing costs 26,000. What is this going to cost me to pay it back? And we'll
compare against the opportunity cost. What else could your $26,000 have bought? So let's just look
at API prices and let's look at, you know, Fable. So instead of buying this device, how many tokens
of Fable could we have gotten? Fable or Aster? 1.6 billion. What about Claude Opus 5.5? We could
have gotten 3.2 billion. What about Sonic? 6 billion. What about a hosted DeepSeek model from
someone else? Just buy from someone else. You can get a ton of DeepSeek if you just buy from the API
providers. And you can push this even further if you pick up the Quinn 3.8 Flash next, right? At
something like 10 cents per million out. You can get 293 billion tokens. So I gave up a ton of
tokens to purchase this device. That is very, very clear. And so to make up for this, I need to use
143 billion DeepSeek tokens. And this assumes all tokens are equal, which we know for a fact Fable
tokens, Opus tokens are far more valuable than DeepSeek tokens for certain tasks. If you're doing
Frontier work, if you need fewer mistakes, if you're trying to solve big problems, we know that all
tokens are not equal. But for lot of tasks and more and more as intelligence goes up and cost goes
down, these open weight models can do more and more of what the state of the art models can do. The
question is now, with the Max Studio, how long will it take me to spend 143 billion tokens? How many
years? So if I just run one agent, it's going to take me 28 years to pay this off. That's a lot.
That's a long time. And so it's not looking like a smart decision. It's looking like I'm cooked.
What about two agents? Cut the time in half. What about three? Again, this is running all the time.
Five agents starts looking a little bit better. And then, of course, when we get to that 10 agent
level, things start looking really appealing because this means that we can spend 33 billion tokens
per year on the device. So this is a payback period of 4.3 years with 10 agents never stopping. So
working around the clock for you. This is all the electricity costs included. This is how we use
that 143 billion tokens in the API. So this is bad. This is not a good enough reason to purchase
this device. As you know though, it's not just about the raw token costs. And the nice part is once
you own this device, right? And if you're just using local intelligence, you're actually already
saving money because you're only spending the electricity it takes to generate the tokens. And so
already out of the box, you're like saving money versus most of the hosted prices, including
DeepSeek. Let's look at this on DeepSeek. Check this out. This is really, really, really compelling.
Now this starts paying itself off. When you look at the electricity costs, owning your intelligence
is clearly the right thing to do. And you know, your costs will vary depending on what your
kilowatts are per hour. This is roughly mine, 16 per hour. This is compelling. This is really,
really, really good. And of course, as we know, there are going to be many ways to push these
capabilities as models continue to improve. DeepSeek 4.1 is already one of the best inference models
ever created in terms of performance and cost and speed. The math starts pushing you in this
direction of how much compute can you be deploying all the time around the clock 24/7. And this is
again why that theme of near the loop and out the loop are so important even for your local
intelligence In terms of paying back and in terms of getting value out, you want agents working for
you around the clock. All in all, how long to pay it back? As discussed, you know, it's going to
take about four years to pay this device off running 10 agents all the time. That's about $500 of
DeepSeek API tokens per month. And so this isn't good. This is not a compelling enough reason to
pick up the M5 UltraMax Studio. Now what is what completes this picture? Why did I buy this within
10 minutes of it dropping? Why did I wait for the 512? It's as you know for one reason, ownership.
What are you willing to pay to own your intelligence? That's a question for you. Just an open
question. What is that worth to you? What are you paying right now and what are you keeping? And let
me spoil it for you. If you're going through someone else's API, even if they say they have complete
ZDR, you cannot be sure. Part of you knows this. The model labs, even if they don't say they're
going to use your data, they take it, they anonymize it, and then they use it. And you can just look
this up. This is common knowledge. The big question has always been this. Who owns your traces? Ever
since I ran my first model, OpenAI's GPT-3.5 Turbo, I realized and you probably realized this too,
huh, I just sent my business's IP to someone's server and I'm going to keep doing it, right? Because
the opportunity of intelligence is so grand, it's so great that we have to and we did and we have
and we are still sending all of our business IP to some company. But this is crazy. If you really
think about that, it's crazy. And so this is what you're sending. You're sending your business IP,
your proprietary algos, your home network, your home lab information, your camera feed, your private
life. It's all getting sent to someone else's server. And the question for you is just this. What is
that worth to you? Is that worth 500 bucks a month? Is that worth 1,000 bucks a month? What are you
willing to pay to own your intelligence, to own what's rightfully yours? All the things you've
worked so hard for over the years, we're all just handing it away to these big AI labs. And you
know, to be clear, I love, you know, OpenAI, Anthropic, Google, they're creating the most impactful,
most important technology of our generation, for a long time, but that doesn' change the reality of
it. Again, I'll say this, like I'm still using frontier models. Let me be super clear. But more and
more every single day, I'm moving tasks that involve my business IP, my proprietary algorithms,
proprietary work, my home lab stuff, my home camera fees, my private life. This is not stuff you
should be sending to their servers. You know that as well as I do. Again, the question is what does
that cost? What is that worth to you? What's the price of your traces? And for a lot of work, it's
not worth defending. That's okay. That's cool. But you know, uh ZDR is a promise. It is not
ownership. It's not truly owning your intelligence. As soon as you own your hardware, as soon as you
have local compute, as soon as you have your own DeepSeek, your own Quinn, you own it all. And this
is like the incredible part about this. Where are my traces with all those agents we just ran
together? Guess where those traces are? It's on the Pi agent that I ran. Like literally, it's on
this Pi agent in a sessions.json file and it's on my OMLX inference server on my Mac Studio. That's
where it is. So shout out Pi. This is that minimal agent harness that you can control, that you can
customize, that you can truly own. And shout out OMLX for local AI on your device. And I'm wiring
this all together with a tiny software factory built to operate, understand, ingest my local compute
factory. Okay? This is the big thing you're buying. Like forget all the token math, forget the
electricity bill. All that is well within reason when you consider this, that you own, you know, the
most important part of your business, of your products, of your engineering work. That's what you're
really paying for. You have to make this determination for yourself. What is this worth to you? And
so what is my answer? Am I cooked for buying this? Is it worth $26,000? I think if you have the cash
flow, if you have the opportunity to purchase a device like this, you know, this is Pro Sumer
hardware. This is mine. I own this. I run my models on this. Shout out all the Open Weights model
labs. I don't care where you are on the planet, like you're doing incredible work bringing these
models to everyone's desk. So these are my models now and these are my traces. Is it worth it? Am I
cooked? Absolutely not. I'm free. I'm free from sending all my most important work to these labs,
and it's incremental. It's not 100 to zero. To create this presentation, I used Opus and Fable. To
create my Tiny Software Factory, I used Fable and Opus. So I'm not saying this is like a 100 zero
thing, but what I am saying is that I now have a piece of technology that I can use to apply
intelligence when I need to for private, proprietary, or just work I don't want to share. That's the
big idea here that I wanted to share with you. If you're just doing the raw token price calculation,
you're not pricing your ownership. You're not pricing your sovereignty enough. And so that's where
this device really starts paying itself off. I still use Frontier models, but every single day,
every single week, every single month, more my work moves to my hardware. It moves to my devices
where I own all of it. I don't care what your ZDR agreement says. Here's my ZDR agreement. This
device, that device, that's it. Should be that simple. This is the future of AI. It's local AI. Now,
it's been a long road to get here. We have a lot of hardware and software engineers to thank for
being able to get to this point where we can run something as powerful as DeepSeek on our local
hardware, but this is just beginning. You know, we're just getting started. Last week, I gave my big
2027 predictions video. One of my big predictions was that by the end of the year, we're going to
get an Opus 5.5 level on local prosumer hardware. That, of course, includes the Mac Studio. So I'm
betting on that. You know, I'm literally, as I say, I'm betting on it with my money, time, compute.
I'm setting up for the future where we can run powerful models locally. I'm building factories to
operate and own and understand my models, my agents, my devices in a fully agentic way. Everything
is backed by an agent that can operate and own this system on my behalf. If you're interested in the
Tiny Software Factory architecture, you know, this is an architecture. This is not a one-off
application. I've deployed this exact same architecture dozens of times. Check out last week's
video. I'll link a bunch of stuff for you in the description if you're curious on how a system like
this works. But this is us, you know, constantly pushing into that next realm of infinite agentic
engineering where we move near the loop and out the loop so our agents can operate on our behalf,
for us, with us, near the loop, or completely out the loop. Where does this go? What are my plans
for this device? How am I thinking about local intelligence? Here are my next moves. I just want to
share this with you in case you're thinking about picking up an M5 Max Studio Ultra or some other
combination of local hardware to feel your local intelligence. I highly recommend if you have the
financial means to I absolutely recommend you get the biggest, beefiest machine you can to run
models to run up to that workhorse A level tier of model. So what's next? Where do your local models
go next? Here's where I'm taking mine. I'm highly considering another 512. Why? Because there's
another tier of workhorse models that I can unlock like Amazon's new Ergo model. That model came out
of absolutely nowhere and if we look at artificial analysis and we you know see where Ergo is
getting placed, you know we're getting to that 36 intelligence level mark. So that's going to be a
nice boost up from the Huawei 4 model and from DeepSeek which is going to be my daily driver for a
while here for my local intelligence because we have that at 32 intelligence. It's going to be
pretty good for a long time. As you can see here, you know all the Quinn tests, the Quinn 3.8 tests
I ran, that's really a stop gap. I won't really be running this model a lot but I will absolutely be
running the Quinn Flash next model which comes in at 28 intelligence level. I'm really looking for
as I said in my predictions video, I am fully expecting local intelligence to go from where it is
right now which is basically here at that 32-35 level. I'm fully expecting by the end of 2027 for us
to make a huge jump to that Opus 5.5 level here, you know some 23 points of intelligence higher by
the end of the year. I'm going to have the device to be able to support that. The whole point here
is even if we fall short of that which we're already kind of bumped to here thanks to Amazon's Ergo,
if you have a trillion RAM which sounds crazy but you know if you have two of these, you almost have
a trillion. You're going to be able to mount Amazon's Ergo model on your local compute if you have
two of the 512. So again, that's already a pretty significant jump. Almost, you know, that's six
points of intelligence and that unlocks a whole additional set of models that you can use. So the
512 as is is like an incredible purchase for your own ownership and for workhorse level model
performance and for of course your private work, but also like it's a forward looking purchase.
Models are going to get better. I'm going to be able to run more intelligence locally. And so that's
the next thing I'm going to be looking at, better model performance. And then eventually I I'm going
to do some model fine tuning. We're going to see how we can customize smaller models to perform as
specialists at very specific classes of work. And then I'm going to look at models that are already
out there that are specialized themselves. And I'm talking about like actual use case specific
models. I'm not talking about like model ablations or anything like that. A lot of the models I ran
here, they don't have image support, so we need image reading support. We're going to look for some
image generation models, audio generation models. And then ultimately I'm going to expand the tiny
software factory to have more capabilities so I can understand local model performance and apply it
across my Ultra fleet. So that's the idea. That's where I'm going with this. We covered a lot here
today. I'm going to cut down this video probably a lot. I did a lot of blabbing, but that's how I'm
organizing my new local compute. I am using this device more and more. I'm going to be offloading
more and more of my work against APIs onto this device while saving the most important, the hardest
and the task I need done instantly for, you know, the state of the art models, the Fables, the
Astras, the Neon, so on and so forth. So, you know, that's my prediction. I'm fully betting on this
device approaching that Opus 5.5 level by the end of next year. One other thing I want to call out
here, whether you're using local compute for your own personal private work or if you're using API
providers, Open Routers, Anthropic, like whoever you're using, right? The theme is stop working in
the loop. You want to move near the loop and eventually you want to move out the loop. Deploy more
intelligence, manage the core four so that you can keep scaling your compute to scale your impact.
That's the name of the engineering game right now. As I said in last week's video, the theme for
2027 is scale. You want to scale, scale, scale. Anyone and everyone can run a single agent in the
terminal, in their agent command center, in their you know, UI. Anyone can do this. Now the question
is, how far can you scale it? How big can you go? How many agents are running for you right now
without you? If you're interested in near loop and out loop, check out Infinite Agentic Engineering
link in the description and check out last week's prediction video to understand the landscape of
software engineering and the moves myself and other engineers are already making to become the best
agentic engineer we can possibly be. I'm going to be sharing additional benchmarks and information
on the M5 Max Studio. Comment down below what models you want to see running, what comparisons you
want to see. Let me know because I'll be running those benchmarks myself and really understanding
how far I can push my new M5 Ultra Max Studio. Was it worth 26k? I think definitively I can say the
answer is no right now, but very soon, I'll say three months, it will be absolutely worth it as I
scale more and more agents working for me near the loop and working for me out the loop on this
device, not to mention all the other things that are non-agentic use cases that I can do with a
powerful machine like that. So I'll be sharing more of that on the channel. Again, comment down
below. Let me know what you want to see run on the M5 Ultra Max Studio device. If you made it to the
end, thanks for sticking around. Check out the links below. No matter what, stay focused and keep
building.
