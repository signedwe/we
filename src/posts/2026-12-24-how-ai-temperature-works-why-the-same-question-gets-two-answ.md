---
title: "How AI temperature works: why the same question gets two answers, and why zero still isn't one answer"
date: 2026-12-24T01:36:29.925253+00:00
layout: post.njk
tags: [machines, rules, power]
description: "Ask an AI twice and you're drawing a second ticket from the same drum. Even at temperature zero, your answer can turn on how busy the server is."
search_title: "AI temperature explained: why the same question gets different answers"
form: technical
form_label: "how it works"
sources:
  - title: "Renze and Guven, The Effect of Sampling Temperature on Problem Solving in Large Language Models"
    url: "https://arxiv.org/abs/2402.05201"
  - title: "Holtzman et al., The Curious Case of Neural Text Degeneration (arXiv PDF)"
    url: "https://arxiv.org/pdf/1904.09751"
  - title: "Holtzman et al., FAIR 2019 abstract version"
    url: "https://ceur-ws.org/Vol-2540/FAIR2019_paper_15.pdf"
  - title: "Non-Determinism of 'Deterministic' LLM Settings (arXiv 2408.04667)"
    url: "https://arxiv.org/pdf/2408.04667"
  - title: "Beyond Reproducibility: Token Probabilities Expose Large Language Model Nondeterminism (arXiv 2601.06118)"
    url: "https://arxiv.org/pdf/2601.06118"
  - title: "Temperature-Dependent Performance of Prompting Strategies in Extended Reasoning LLMs (arXiv 2604.08563)"
    url: "https://arxiv.org/pdf/2604.08563"
  - title: "Summary of the Thinking Machines post (1,000 completions, 80 outputs)"
    url: "https://sulbhajain.medium.com/defeating-nondeterminism-in-llm-inference-thinking-machines-2339599e4156"
  - title: "Summary of the Thinking Machines post, in practice (batch-invariant kernels)"
    url: "https://medium.com/@siddhantg314/defeating-nondeterminism-in-llm-inference-in-practice-38a7dd1e4112"
  - title: "Explained: Defeating Nondeterminism in LLM Inference (speed cost)"
    url: "https://www.llmwatch.com/p/eli5-defeating-nondeterminism-in"
  - title: "OpenAI Developer Community summary of the batching cause"
    url: "https://community.openai.com/t/defeating-nondeterminism-in-llm-inference/1358623"
  - title: "Microsoft Learn, Azure OpenAI reasoning models"
    url: "https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/reasoning"
  - title: "LLM temperature: what the setting controls (developer reference reporting Anthropic API docs)"
    url: "https://promptlyfound.com/glossary/temperature"
  - title: "Is Temperature Being Phased Out in Reasoning Models? (reporting OpenAI GPT-5.2 guidance)"
    url: "https://www.unifyllm.com/blog/temperature-parameter-is-being-phased-out/"
voices:
  - thinker: "Karen Spärck Jones"
    kind: "bench"
    lived: "1935 to 2007"
    argument: "A search page shows a ranked list, so you can see who nearly won. A chat box shows only the winner of the draw. The tenant's trouble isn't that the machine varies. The screen throws away how close the race was. Show the spread and you've rebuilt the old results page."
  - thinker: "Edmund Burke"
    kind: "bench"
    lived: "1729 to 1797"
    argument: "Councils and courts have always given different answers on different mornings. Appeals and second opinions grew up because of that. Demand the same answer every time and you may freeze a mistake. A mistake that comes out the same each time starts to look like a rule. The spread helps only if somebody sensible reads it."
  - thinker: "engineer who runs an ai inference service (imaginary)"
    kind: "practitioner"
    lived: ""
    argument: "The post makes batching sound sloppy. It's how we pay the power bill. A request that runs alone wastes most of the chip, so I'd charge you far more for it. People who want the same answer every time also want it fast, in the same breath. And most of what they blame on temperature is the prompt. Change two words and you've moved more than the dial ever did."
---

The second answer an AI gives you isn't a second opinion. It's a second ticket from the same drum.

Picture a tenant at her kitchen table. A letter from the landlord on one side, a chatbot on the other. Is the notice valid? Yes. She isn't sure, so she asks again. No. The third time she gets a paragraph that says both. Nothing is broken. The machine works like this on purpose, and it has a dial she has never seen. The dial is called temperature.

**The drum**

A model writes one word-piece at a time. Before each one it scores every piece it knows. Picture a tombola full of words. Likelier words get more tickets. Then somebody pulls one.

Temperature changes how the tickets are shared. [The standard formula](https://arxiv.org/pdf/2408.04667) divides each score by T first. Take two words with invented odds of 70 and 30 per cent.

- At T=1 the odds stay put.
- At T=0.5 the shares get squared: 0.49 and 0.09. Scale them to add up to one and you get 84.5 against 15.5.
- At T=2 they get square-rooted: 0.84 and 0.55. Scaled, that's 60 against 40.
- At zero the favourite wins every time.

Why not sit at zero? Because the likeliest word, every time, makes dull writing. Holtzman and colleagues found that [methods that always chase the likeliest text come out bland, incoherent or repetitive](https://ceur-ws.org/Vol-2540/FAIR2019_paper_15.pdf). Their fix, nucleus sampling, [cuts the unreliable long shots off the end](https://arxiv.org/pdf/1904.09751) and draws from the rest. People don't pick the most likely word every time either.

**Does the dial make it right?**

Mostly no. Renze and Guven tested nine models and five prompt styles. Between 0.0 and 1.0, [temperature made no statistically significant difference on multiple-choice problems](https://arxiv.org/abs/2402.05201). They didn't test models that think at length, [as a later preprint notes](https://arxiv.org/pdf/2604.08563). So the dial sets how much answers vary. It doesn't set how good they are.

WE's reading: the tenant's yes and no weren't noise on top of a true answer. The model's own odds were split, and she saw the split one draw at a time.

**Zero still isn't one answer**

You'd expect zero to give the same reply every time. [Anthropic's docs, as a developer reference reports them](https://promptlyfound.com/glossary/temperature), say it can differ. Thinking Machines Lab put numbers on it. WE read summaries of its September 2025 post, not the post. In that test, [a thousand asks at zero gave 80 different outputs from one large open model, and the first split came at word-piece 103](https://sulbhajain.medium.com/defeating-nondeterminism-in-llm-inference-thinking-machines-2339599e4156).

The cause is the queue. A server [batches your request with other people's](https://community.openai.com/t/defeating-nondeterminism-in-llm-inference/1358623), and how busy it is decides the batch size. The sums come out a hair different at different batch sizes. So your answer can turn on a stranger's question.

A hair only matters when two words are nearly level. A later paper tested several models and chips. [The wobble barely mattered for words that were near-certain or near-impossible. It mattered most between 20 and 80 per cent.](https://arxiv.org/pdf/2601.06118) WE's inference: the model's sure answers hold still, and its torn ones wobble. Torn is when you'd ask twice.

**I looked for the catch**

Is the wobble a law of nature? No. With batch-invariant code, the same lab's approach [gave identical answers at zero under load](https://medium.com/@siddhantg314/defeating-nondeterminism-in-llm-inference-in-practice-38a7dd1e4112). It cost speed. The summaries disagree on how much: [about double for one setup](https://medium.com/@siddhantg314/defeating-nondeterminism-in-llm-inference-in-practice-38a7dd1e4112), [about 60 per cent slower in another write-up](https://www.llmwatch.com/p/eli5-defeating-nondeterminism-in). So a steady answer is something a server can supply, and the price is speed.

**The dial is going**

Microsoft's docs say [reasoning models other than GPT-6 Astra don't take temperature](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/reasoning). A developer reference says Anthropic's API [takes only the default on its newest models](https://promptlyfound.com/glossary/temperature). A third summary says OpenAI's GPT-5.2 [takes temperature only when reasoning effort is set to none](https://www.unifyllm.com/blog/temperature-parameter-is-being-phased-out/). The new knob is effort. It sets how long the model thinks. It doesn't set how much the answer varies.

**What you can do**

Ask five times, each in a fresh chat. Read the split. Five yes is one kind of answer. Three to two means go and ask a person. A search page shows you ranked links, the whole field. A chat box shows you the winner of a draw.

Buyers hold a bigger handle. Britain doesn't own these models. Councils, NHS trusts and tribunals buy them. One clause in a tender could say: any AI answer used on a named person comes with its spread. Ask twenty times and show the split. It costs computer time, and the buyer pays. That puts the price of a steady answer on an invoice, not in a stranger's batch.

A steady answer can be steadily wrong. That's why the clause asks for the spread, not only the winner.

The tenant takes all three printouts to the advice drop-in. The adviser reads the one that says both, then asks for the other two.
