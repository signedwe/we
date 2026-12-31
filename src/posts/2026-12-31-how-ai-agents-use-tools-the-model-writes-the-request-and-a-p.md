---
title: "How AI agents use tools: the model writes the request and a program decides whether to run it"
date: 2026-12-31T00:33:09.051353+00:00
layout: post.njk
tags: [machines, power, rules]
description: "No AI model has ever clicked anything. It writes a request; a program reads it and decides whether to run it."
search_title: "How AI agents use tools: the model asks, your code decides"
form: technical
form_label: "how it works"
sources:
  - title: "How tool use works - Claude Platform Docs"
    url: "https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works"
  - title: "Tool use with Claude - Claude Platform Docs"
    url: "https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview"
  - title: "Server tools - Claude Platform Docs"
    url: "https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools"
  - title: "ReAct: Synergizing Reasoning and Acting in Language Models (arXiv 2210.03629)"
    url: "https://arxiv.org/abs/2210.03629"
  - title: "Toolformer: Language Models Can Teach Themselves to Use Tools (arXiv 2302.04761)"
    url: "https://arxiv.org/abs/2302.04761"
  - title: "τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (arXiv 2406.12045)"
    url: "https://arxiv.org/abs/2406.12045"
  - title: "τ-bench, full text (HTML)"
    url: "https://arxiv.org/html/2406.12045v1"
  - title: "OpenAI Function Calling Example (third-party guide; OpenAI's own pages not opened)"
    url: "https://www.su8.codes/blog/function-calling-tutorial"
voices:
  - thinker: "Edmund Burke"
    kind: "bench"
    lived: "1729 to 1797"
    argument: "Imaginary Burke says the post treats a veto as a line of code. The old vetoes were people. A clerk could refuse a payment because the whole office would back him. Nobody wrote down why. An if-statement carries none of that. The builder copies the shape of the check and leaves out the habit that made it work."
  - thinker: "Guy Debord"
    kind: "bench"
    lived: "1931 to 1994"
    argument: "Imaginary Debord says the Approve button is a picture of control. It stands in for control. Press it often enough and the click becomes the product. The firm can show an auditor a human in the loop. The human is now part of the show. Owning the pause means little if it only records that somebody said yes."
  - thinker: "agent developer"
    kind: "practitioner"
    lived: ""
    argument: "An imaginary developer who builds these loops says the loop is the easy part. The hard part is choosing what to stop on. Stop on everything and people click yes without reading by the second afternoon. Stop on too little and one bad request sails through. The dangerous slips are often small reads, not big payments. A harmless-looking lookup can be the first half of a leak. The post is right that the pause is cheap to build. It is wrong to say it is cheap to keep honest."
---

An AI agent has never done anything. It writes requests, and a program decides whether to grant them.

Every "agent" on sale works this way, and the manuals say so. [Anthropic's documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) calls tool use an agreement between your application and the model. You give the model a list of tools. When it wants one, it doesn't run it. It stops and sends back [a block with the tool's name and its arguments](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview). Your code reads that, does the job and returns the result. Then the model writes again. The docs give the basic loop as ["while stop_reason == "tool_use", run the tools and continue the conversation"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works).

OpenAI's side looks the same. I couldn't open OpenAI's own pages. [A third-party guide](https://www.su8.codes/blog/function-calling-tutorial) says the API returns the function and its arguments, and the developer's code does the running. Treat that as a report, not a citation.

Picture an order slip on a kitchen rail. The model writes the slip. It can write "refund this customer in full" as smoothly as "weather in Leeds". Whether anything gets cooked depends on the kitchen.

## Where it came from

Nobody built hands. They built a habit. In 2022 the [ReAct paper](https://arxiv.org/abs/2210.03629) had a model alternate between writing out its thinking and writing an action, such as a Wikipedia lookup. A program carried the action out. In 2023 [Toolformer](https://arxiv.org/abs/2302.04761) showed a model could teach itself where to drop API calls into its own text. The one condition was that a tool's inputs and outputs could be written as text.

So an action is a string with a convention attached. Writing the right string is the skill. The doing was never the model's.

## The one place where the power sits

Everything an agent does passes through one spot. A program reads the slip there. The builder can cap the amount, check a list, keep a log, ask a person or refuse. Or run it without looking.

The loop as the docs sketch it has no pause in it. A pause is something a builder adds. So when a company calls its agent autonomous, it means that one spot was left on yes. "Human in the loop" means someone wrote an if-statement. Both are cheap to write. That's why nobody gets to say the machine decided.

Here's the obvious objection. The model doesn't always hand you the slip. Anthropic also offers [server tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools), such as web search, that run on Anthropic's side. You don't send a result back for those. A loop runs at the provider, and your code sees the outcome afterwards. That exception is the more interesting half. Your veto lives wherever the loop lives. Web search is harmless to run unasked. A provider-run tool that could spend money would be different. I haven't seen one in these docs.

## Why a pause matters

The slip looks the same whether the model is about to be right or wrong. The [τ-bench paper](https://arxiv.org/abs/2406.12045) tested tool-using agents on retail customer-service tasks. Its authors added a consistency score: the chance that every one of k repeat runs of a task succeeds. Their best GPT-4o agent got through better than six tasks in ten on a single try. For eight clean runs in a row, [the score fell under a quarter](https://arxiv.org/html/2406.12045v1). Both figures are per task, from one model and one domain. The model dates from 2024, and I haven't checked newer ones. Still, an agent that works six times in ten will run a bad slip as readily as a good one. A program that only says yes can't tell them apart.

## Five years on

This next bit is made up. M. keeps the books for a small firm in Hull, in 2031. Her supplier-invoice agent runs on her own laptop. A short loop around it was written by her nephew one Sunday. Every payment waits for her thumb. The agent's slip shows in plain words: *pay this invoice, to this account, this sum*. No lab's server sees the pause, because the pause isn't on a lab's server.

That is what WE wants. Britain doesn't own the labs. Every British buyer owns the place where the slip is read. That goes for a small firm, an NHS trust and a council alike. A buyer who keeps the loop on its own side, and asks of every tool "whose machine runs this?", holds something the lab can't sell it. Put it in the contract. Put it in the procurement rules. And stop taking "autonomous" as a feature of the model.

M. pressed No. The invoice was from a firm that didn't exist. The agent wrote the slip again, with better spelling.
