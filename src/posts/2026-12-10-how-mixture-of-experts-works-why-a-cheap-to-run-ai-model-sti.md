---
title: "How mixture of experts works: why a cheap-to-run AI model still needs a huge memory"
date: 2026-12-10T00:16:02.488231+00:00
layout: post.njk
tags: [machines, ownership, money]
description: "A model that uses 37bn of its 671bn weights per answer is cheap to run only if enough people are on it at once. The sums got cheap. The memory didn't. The cheapest AI answer goes to whoever has the bi"
search_title: "Mixture of experts explained: why sparse AI models still need huge memory"
form: technical
form_label: "how it works"
sources:
  - title: "Mixtral of Experts (arXiv 2401.04088)"
    url: "https://arxiv.org/pdf/2401.04088"
  - title: "OLMoE: Open Mixture-of-Experts Language Models"
    url: "https://arxiv.org/pdf/2409.02060"
  - title: "RouterInterp: Understanding Superposed Specialisation in Mixture of Experts Routing"
    url: "https://arxiv.org/pdf/2610.11775"
  - title: "Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer"
    url: "https://arxiv.org/pdf/1701.06538"
  - title: "Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity"
    url: "https://arxiv.org/abs/2101.03961"
  - title: "DeepSeek-V3 Technical Report"
    url: "https://arxiv.org/abs/2412.19437"
  - title: "DeepSeek-V3 on Hugging Face"
    url: "https://huggingface.co/deepseek-ai/DeepSeek-V3"
  - title: "XShare: Collaborative in-Batch Expert Sharing for Faster MoE Inference"
    url: "https://arxiv.org/html/2602.07265"
  - title: "Rethinking LLM Inference Bottlenecks: Insights from Latent Attention and Mixture-of-Experts"
    url: "https://arxiv.org/html/2507.15465"
  - title: "Demystifying the Mixture of Experts Serving Tax (MLSys 2026)"
    url: "https://proceedings.mlsys.org/paper_files/paper/2026/file/42a452cbafa9dd64e9ba4aa95cc1ef21-Paper-Conference.pdf"
  - title: "MegaScale-Infer: Serving Mixture-of-Experts at Scale with Disaggregated Expert Parallelism"
    url: "https://arxiv.org/pdf/2504.02263"
  - title: "Geometric Routing Enables Causal Expert Control in Mixture of Experts"
    url: "https://arxiv.org/pdf/2604.14434"
voices:
  - thinker: "Adam Smith"
    kind: "bench"
    lived: "1723 to 1790"
    argument: "Imaginary Smith would see his own chapter title in this. The division of labour is limited by the extent of the market, and a sparse model is that rule in silicon. More specialist parts pay only when enough work arrives to keep each one busy. He would reject the gloom. A big market is the good news. The fault is a single seller of the crowd, not the crowd. And he would note that these experts split by place in a sentence, not by trade, so the pin factory is a poor picture. The cure he'd want is many sellers competing for the same pooled demand."
  - thinker: "Elinor Ostrom"
    kind: "bench"
    lived: "1933 to 2012"
    argument: "Imaginary Ostrom would call the shared rack a canal, not a bus. Filling it is easy. The hard part is who gets water at 8:02 when every surgery wants it at once. Groups that write their own turn-taking rules and watch each other's use do better than rules handed down by a designer. A rack that a hundred and forty surgeries own jointly, with no rule for the hot hour, gets a rule anyway. It comes from whoever runs the machine. She would doubt a dashboard that reads none without asking who was turned away to make it so."
  - thinker: "inference engineer"
    kind: "practitioner"
    lived: ""
    argument: "This is an imaginary inference engineer. The post treats customers as the crowd, but a batch is requests in flight in the same instant, not people on a payroll. A hundred and forty surgeries might put only a handful of requests on the rack at any moment, so the fill depends on seconds, not staff numbers. What costs me sleep is hot experts. A few pile up with tokens while the other chips wait, and spreading that load is most of the job. And a lone user at home isn't doomed. You keep the busy parts on the graphics card and the rest in ordinary memory. What you pay for is memory size, not speed."
---

The cheapest AI answer goes to whoever already has the biggest crowd on the machine. A design called mixture of experts makes that so, and its name hides it.

Start with the name. The [Mixtral paper](https://arxiv.org/pdf/2401.04088) went looking for experts. Its authors checked whether some had specialised during training in mathematics, biology, philosophy and the like. The [OLMoE team](https://arxiv.org/pdf/2409.02060) later charted Mixtral's routing. Its experts were used close to evenly, in every layer and every domain. [A later paper](https://arxiv.org/pdf/2610.11775) sums up the result: routing follows syntax more closely than topic. In code, the Mixtral authors report, the indentation tokens went to the same experts.

So what is an expert? In Mixtral it's one of eight parallel feed-forward blocks. At every layer, for every token, a router picks two of the eight and adds their answers together. Nobody hired a chemist.

The idea is older than the label. A [2017 paper](https://arxiv.org/pdf/1701.06538) built a layer of up to thousands of feed-forward sub-networks, with a gate that wakes only a few. The [Switch Transformer](https://arxiv.org/abs/2101.03961) cut that to one expert per token. Its authors said earlier versions were held back by complexity, communication costs and training instability.

**What the trick buys is arithmetic.** Mixtral has 47 billion parameters and [uses about 13 billion per token](https://arxiv.org/pdf/2401.04088). DeepSeek's [V3 report](https://arxiv.org/abs/2412.19437) gives 671 billion in total and 37 billion activated per token. Divide: 37 by 671 is 5.5%. Per token, the chips do about a eighteenth of the multiplying a dense model of that size would do (671 divided by 37 is 18.1).

**What it doesn't buy is memory.** Mixtral's paper says the memory needed to serve it follows the 47 billion, not the 13. At eight bits a weight, one byte each, DeepSeek's 671 billion is 671 gigabytes. All of it has to sit somewhere fast. "Open weights" is the right to download that. It isn't the means to hold it.

**Then comes the bus.** Alone at a keyboard, your token calls on its few experts and the rest sit idle. In a busy data centre, thousands of people's tokens arrive in the same instant, and each picks different experts. A [serving paper](https://arxiv.org/html/2602.07265) finds that at moderate batch sizes most experts must be loaded, and at large ones nearly all. While the machine writes an answer, it spends its time fetching weights from memory instead of multiplying. The bus runs the whole route whether it carries one passenger or sixty.

The fare falls as the bus fills. One group of engineers says these models [need large batches to keep chips busy](https://arxiv.org/html/2507.15465). The [MLSys 2026 serving-tax paper](https://proceedings.mlsys.org/paper_files/paper/2026/file/42a452cbafa9dd64e9ba4aa95cc1ef21-Paper-Conference.pdf) finds the penalty peaking at medium batch sizes, which are common in practice. A [serving system](https://arxiv.org/pdf/2504.02263) that its authors say runs in their company's inference services cut the cost of the same traffic by 1.5 to 2 times. It put attention work and expert work on different chips.

This next bit is WE's reading, not the papers'. The trick cut the cost of thinking and tied what was left to audience size. Whoever has the most requests in flight in the same second pays least per token. The worst-placed sit in the middle: too many users for a desk, too few to fill a rack.

**The case against.** Newer models may have real experts. A [2026 preprint](https://arxiv.org/pdf/2604.14434) reports individual experts with clear roles, sorted by kind of word. The OLMoE authors suggest Mixtral's flat routing may come from starting life as a copy of a dense model. So "not really experts" is solid for Mixtral and looser for its finer-grained successors. Even the newer finding is about grammar, not subjects. And the router chooses again at every layer, so one chemistry question meets a different set of experts on the way down. Nobody can lift out the chemistry expert and sell it.

**What this rearranges.** The old rule was that a bigger model costs more per answer. That was a price, paid in arithmetic. Sparsity broke the rule and moved the bill to two places: how much fast memory you own, and how many people already queue at your door. The 671 gigabytes are made of what everybody wrote. The crowd that makes them cheap is everybody too, typing.

**What you can do now.** When a model is sold by its active parameters, ask for the total. The active number tells you what an answer costs the operator. The total tells you what you'd need to own.

**Five years out, made up.** Take a practice manager called R. in a Stockport surgery. She is not real, and neither are the hundred and forty surgeries she shares a rack with. They own it together, in a rented unit, running an open model, and each surgery has a vote on the rules. None of them could fill a rack alone. What only they can bring is the crowd, because every Monday at eight their phones ring together. R. checks one line on the dashboard before the kettle boils: empty seats on the bus. At 8:02 it reads none.
