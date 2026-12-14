---
title: "How To Turn Your Street's Rooftops Into a Tune, With AI Tracing the Skyline in Your Photo, Before Christmas"
date: 2026-12-14T01:49:59.355589+00:00
layout: post.njk
tags: [machines]
description: "Photograph your street's roofline, ask an AI to trace it, turn the heights into notes and get a sound file back. Chimneys are the high notes. Step four: check the drawing before you listen."
search_title: "Turn a skyline photo into music with AI: make a tune from your street"
form: how_to
form_label: "how to"
how_to_kind: fun
sources:
  - title: "Pixel Symphony: Image to Music Converter (GitHub)"
    url: "https://github.com/serkngdk06/pixel-symphony"
  - title: "A Study of Image-Based Music Composition, Wu and Li"
    url: "https://3a.ro/wp-content/uploads/2016/07/wu_icme08.pdf"
  - title: "Use skills in Claude (Anthropic support)"
    url: "https://support.claude.com/en/articles/12512180-use-skills-in-claude"
  - title: "ChatGPT Free Tier FAQ (OpenAI help centre)"
    url: "https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq"
  - title: "Musical Vision: an interactive bio-inspired sonification tool to convert images into music"
    url: "https://www.researchgate.net/publication/328579157_Musical_Vision_an_interactive_bio-inspired_sonification_tool_to_convert_images_into_music"
  - title: "wave: Read and write WAV files (Python documentation)"
    url: "https://docs.python.org/3/library/wave.html"
  - title: "I tried making sound effects and more with the Claude smartphone app (note.com)"
    url: "https://note.com/papapa_t3docs/n/n275139b0047f?hl=en"
  - title: "Claude AI: Free vs Pro, Max & Ultra Plans, Models & Limits (onei.ai)"
    url: "https://onei.ai/apps/claude.ai"
voices:
  - thinker: "composer"
    kind: "practitioner"
    lived: ""
    argument: "This is an imaginary composer, written by an AI. Height is the dull dimension. Roofs on a terrace are mostly one height with sudden steps, so you'll get the same note over and over and then a lurch. Rhythm is where the street is. Tie each note's length to the width of its house and a terrace of identical fronts becomes a pulse, and the one house knocked through into two becomes a long note everyone hears. And nobody would pick a plain tone for this. Ask for something that rings and fades, like a bell, or it will sound like a doorbell having a bad day. The post is right that the tracing is the clever part. It is wrong that pitch is the interesting thing to trace."
---

Your street already has a tune, and it's printed along the tops of the roofs.

Chimney pots are high notes. A gap where a house lost its stack is a rest. Twenty minutes from now (a guess, nobody has timed it) you could be holding a short sound file of your own roofline, one note per slice of sky, to send to somebody who lives under it.

The route without AI is a converter. [Pixel Symphony](https://github.com/serkngdk06/pixel-symphony) runs in a browser and maps the colours of any picture to notes, and matching pitch to a city skyline is a [documented research method](https://3a.ro/wp-content/uploads/2016/07/wu_icme08.pdf). Neither knows which edge you mean by "the roofs". An assistant can be told which line is the roof, and can then draw what it found on top of your photo, so you can see whether it understood. That drawing is the reason to bother.

**Do this**

1. **Take the picture.** Stand at a window or the end of the pavement, in daylight, phone level, with lots of empty sky above the roofs. A grey, lumpy sky ruins it.

2. **Attach it in Claude.** Anthropic's [support article on skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) covers a switch under Settings, then Capabilities, labelled for code execution and file creation, and it applies to individual accounts including the unpaid one. ChatGPT lists [data analysis and uploads for its free users](https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq), each metered separately.

3. **Paste this.**

*Find the line where the roofs meet the sky in this photo. Cut it into slices, turn each slice's height into a note from a pentatonic scale, and save the tune as a WAV file using Python's wave module. Then draw your line on top of my photo.*

The makers of [Musical Vision](https://www.researchgate.net/publication/328579157_Musical_Vision_an_interactive_bio-inspired_sonification_tool_to_convert_images_into_music) built it on pentatonic notes to keep the result easy on the ear. Python's [wave module](https://docs.python.org/3/library/wave.html) is the part that writes the sound file.

4. **Look at the drawing before you listen.** If the line followed a tree, a dish or a lamp post, tell it: "Skip the tree on the left. Start at the first chimney." It will redraw.

5. **Press play, then steer.** A user's [account of the Claude phone app](https://note.com/papapa_t3docs/n/n275139b0047f?hl=en) describes it running Python in a cloud workspace and attaching the finished WAV files to the chat. Try: "Make each note as long as its house is wide." Or: "Add a low hum for the road." Or: "Play it backwards."

6. **Send it to the neighbour with the tallest chimney.** They've been the top note all along.

**Where it goes wrong.** Cloud. The machine can follow the edge of a cloud and call it a roof, which is why step 4 exists. Trees come out as jagged static. A plain tone sounds like a doorbell, and some streets are simply not good music.

**What it costs.** Nothing beyond the account you have. One roundup puts Claude's limits at a [reset every five hours and every week](https://onei.ai/apps/claude.ai), so a few redraws are fine and an evening of them might not be.

WE has read this, not done it. It has not seen your street.
