---
title: "How AI model quantization works: why a 4-bit copy runs on your laptop and forgets some languages first"
date: 2026-12-17T01:01:47.024276+00:00
layout: post.njk
tags: [ownership, machines]
description: "A 4-bit AI model is a copy, and the copier picks what to lose. English and code tests show almost none. One multilingual study: Japanese dropped 1.7% on automatic tasks, 16.0% by human raters."
search_title: "AI model quantization explained: what a 4-bit copy loses"
form: technical
form_label: "how it works"
sources:
  - title: "GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers (arXiv abstract)"
    url: "https://arxiv.org/abs/2210.17323"
  - title: "GPTQ preprint v1 (PDF)"
    url: "https://arxiv.org/pdf/2210.17323v1"
  - title: "LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale (arXiv abstract)"
    url: "https://arxiv.org/abs/2208.07339"
  - title: "LLM.int8() (arXiv PDF)"
    url: "https://arxiv.org/pdf/2208.07339"
  - title: "LLM.int8() (NeurIPS 2022 paper)"
    url: "https://proceedings.neurips.cc/paper_files/paper/2022/file/c3ba4962c05c49636d4c6206a97e9c8a-Paper-Conference.pdf"
  - title: "The case for 4-bit precision: k-bit Inference Scaling Laws"
    url: "https://arxiv.org/abs/2212.09720"
  - title: "Findings of ACL 2024: evaluating quantized LLMs"
    url: "https://aclanthology.org/2024.findings-acl.726.pdf"
  - title: "\"Give Me BF16 or Give Me Death\"? Accuracy-Performance Trade-Offs in LLM Quantization"
    url: "https://arxiv.org/pdf/2411.02355"
  - title: "How Does Quantization Affect Multilingual LLMs? (HTML)"
    url: "https://arxiv.org/html/2407.03211"
  - title: "How Does Quantization Affect Multilingual LLMs? (PDF)"
    url: "https://arxiv.org/pdf/2407.03211"
  - title: "English K_Quantization of LLMs Does Not Disproportionately Diminish Multilingual Performance"
    url: "https://arxiv.org/html/2503.03592v2"
  - title: "Preprint on calibration sets for multilingual quantization (arXiv 2601.18306)"
    url: "https://www.arxiv.org/pdf/2601.18306"
  - title: "QLoRA: Efficient Finetuning of Quantized LLMs"
    url: "https://arxiv.org/abs/2305.14314"
voices:
  - thinker: "Karen Spärck Jones"
    kind: "bench"
    lived: "1935 to 2007"
    argument: "Imaginary Spärck Jones starts with weighting. In search, a word that turns up everywhere tells you little, so the rare word gets more weight. Squeezing a model does close to the reverse. The loudest value sets the ruler and the quiet ones round to nothing. The sample text then decides which quiet things get saved. Pick English only and you've written a weighting scheme without saying so. The fix isn't a bigger model. It's a published note of what the sample was."
  - thinker: "Elinor Ostrom"
    kind: "bench"
    lived: "1933 to 2012"
    argument: "Imaginary Ostrom likes K. and doubts the ending. A community that squeezes and tunes its own copy is doing what fishing villages did with their own boundaries and checks. She'd ask who holds the shared source. Local rules last when the resource stays put and members can see each other's catch. Here the lab can stop releasing weights, change the licence, or ship a model nobody can squeeze. A commons that depends on a landlord's goodwill is a tenancy with good manners."
  - thinker: "machine learning engineer who ships squeezed models"
    kind: "practitioner"
    lived: ""
    argument: "Imaginary engineer here. The squeeze is the easy afternoon. The job is what comes after. You build a test set from your own users' real prompts and argue about which losses you can live with. Nobody ships on a benchmark average. You also fight over file formats and which program runs what. And the sample text is rarely a decision. It's whatever was lying in the script. You're right that it matters. Most of us never thought of it as a choice."
---

Every AI model you run at home is a copy, and whoever made the copy chose what to lose.

You've probably felt it. The file on your laptop has the same name as the one on the website. It takes a fraction of the space and it's a little duller. Nobody says why.

A model is a very long list of numbers. Each one is normally stored in 16 bits. Squeezing a model means rewriting each number with fewer bits, so the list shrinks and every entry gets coarser. A 2022 method called [GPTQ](https://arxiv.org/abs/2210.17323) squeezed a 175-billion-number model to 3 or 4 bits each [in about four GPU hours](https://arxiv.org/pdf/2210.17323v1). The result ran on [a single GPU](https://arxiv.org/abs/2210.17323).

Here's the sum. 175 billion numbers at 16 bits is 350 gigabytes. At 8 bits it's 175, which matches the halving [the LLM.int8() authors reported](https://arxiv.org/abs/2208.07339). At 4 bits it's 87.5. At 3 bits it's about 65.6. One model, four sizes.

The trick is a ruler. A row of numbers shares one ruler, and the marks are spaced to fit the biggest value in the row. [The 8-bit method scales by the largest absolute value](https://arxiv.org/pdf/2208.07339). Put a lorry in a row of pencils and the marks end up a metre apart. Every pencil rounds to zero.

Big models have lorries. [Once a model reaches about 6.7 billion parameters, a few giant values appear and ordinary rounding fails](https://proceedings.neurips.cc/paper_files/paper/2022/file/c3ba4962c05c49636d4c6206a97e9c8a-Paper-Conference.pdf). The fix keeps those few dimensions in 16 bits and rounds [the other 99.9 per cent](https://arxiv.org/pdf/2208.07339) to 8.

How low can you go? Tim Dettmers and Luke Zettlemoyer ran [more than 35,000 experiments](https://arxiv.org/abs/2212.09720) and found 4 bits almost universally best for total model size against zero-shot accuracy. Later tests mostly agree. [An ACL 2024 study](https://aclanthology.org/2024.findings-acl.726.pdf) found 4-bit models comparable to their unsqueezed originals on most benchmarks. [A 2024 comparison](https://arxiv.org/pdf/2411.02355) found 4-bit models kept 98.9 per cent of the full-precision model's coding score.

So for English and for code, the copy is nearly free. Those are the tests that got run. One later team notes that [work on squeezing models is by and large evaluated in English only](https://arxiv.org/pdf/2407.03211).

That team went and checked other languages. The damage is uneven, and where humans checked, the standard tests understated it. For Japanese, [the automatic tasks showed a 1.7 per cent average drop against the full-precision version of the same model. Human raters on realistic prompts reported 16.0 per cent](https://arxiv.org/html/2407.03211). Non-Latin scripts fared worst and maths degraded fastest.

Another paper found no such pattern. It squeezed different models a different way and [saw no significant extra harm to non-English tasks](https://arxiv.org/html/2503.03592v2) in Norwegian and Malayalam. It also says [naturalness is hard to judge without native speakers](https://arxiv.org/html/2503.03592v2). Two studies, two sets of models, so I'm not adding them up. They agree on one thing: only someone who reads the language can tell.

There's a second choice hidden in the squeeze. Most methods tune themselves on sample text first. [A 2026 preprint says those samples are typically small and English-only](https://www.arxiv.org/pdf/2601.18306), and reports that non-English and mixed samples can beat English-only ones on its measure. So whoever holds the ruler decides which language the rounding protects.

They have to hold the weights. Nobody squeezes a model behind an API. With open weights you can go further. [QLoRA](https://arxiv.org/abs/2305.14314) froze a 4-bit copy and trained small add-ons on top, which let one 48GB GPU fine-tune a 65-billion-parameter model.

That's the one crack in the founding claim of this site, that AI is made from what everybody wrote and owned by a handful. The handful own the original. They decide whether a copy may exist at all. What everyone else can own is a lossy copy, and the loss lands where the lab's tests weren't looking.

Now imagine 2031. K. is made up. She subtitles Tamil films and keeps twenty years of her own subtitle files on a drive. She squeezes an open model herself, using those files as the sample text. She hands two copies to two readers and doesn't say which is which. Nobody else will ever audit her copy.

The human raters in the 2024 multilingual study wrote their scores in [Spanish, French, Korean, Japanese and English](https://arxiv.org/html/2407.03211). Tamil wasn't among them.
