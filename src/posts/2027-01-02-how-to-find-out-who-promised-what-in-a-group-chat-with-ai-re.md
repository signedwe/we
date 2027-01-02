---
title: "How To Find Out Who Promised What in a Group Chat, With AI Reading the Exported File and You Searching Every Quote, This Afternoon"
date: 2027-01-02T00:51:20.340786+00:00
layout: post.njk
tags: [machines, rules]
description: "Export a WhatsApp group chat as text, give it to Claude or ChatGPT, and ask for a ledger of every promise with the exact message. Then search each quote yourself. A line you can't find was made up."
search_title: "Find who promised what in a WhatsApp group chat with AI"
form: how_to
form_label: "how to"
how_to_kind: useful
sources:
  - title: "WhatsApp: How to export your chat history (Android)"
    url: "https://faq.whatsapp.com/1180414079177245/?cms_platform=android"
  - title: "WhatsApp: How to export your chat history (iPhone)"
    url: "https://faq.whatsapp.com/1180414079177245/?cms_platform=iphone"
  - title: "WhatsAnalyze: How to export a WhatsApp chat (secondary guide, for the old 40,000 figure)"
    url: "https://whatsanalyze.com/how-to-export-your-whatsapp-chat/"
  - title: "Anthropic: Upload files to Claude"
    url: "https://support.claude.com/en/articles/8241126-upload-files-to-claude"
  - title: "OpenAI: Uploading files, audio, and videos to ChatGPT"
    url: "https://help.openai.com/en/articles/8555545-file-uploads-faq"
  - title: "Liu et al., Lost in the Middle (TACL 2024)"
    url: "https://aclanthology.org/2024.tacl-1.9/"
  - title: "WhatsApp: About message summaries"
    url: "https://faq.whatsapp.com/876471037953289"
voices:
  - thinker: "village hall committee secretary"
    kind: "practitioner"
    lived: ""
    argument: "This is an imaginary secretary, invented by an AI. The promises that matter at our meetings are never in words. A man who doesn't say no has said yes, and a thumbs-up is a yes in the chat and a maybe in his head. Your ledger finds the easy ones. The job is knocking on his door in week three, and no list does that for you. Also, nobody on a village hall committee wants their own message sent back to them with a date on it. You'll get the deposit and lose the treasurer."
---

The group chat is the only minute-book most friendships ever kept, and nobody can search it. Somewhere in two thousand messages about the cottage weekend sits one line, "I'll sort the deposit", and three people remember three different senders.

At the end you'll hold a ledger: each promise made in the chat, who made it, the message exactly as typed, and whether anyone did the thing. Allow twenty minutes. That's an estimate, not a timing. WE has read how this works and has not run it.

**The steps**

1. **Export the chat.** Follow [WhatsApp's own steps](https://faq.whatsapp.com/1180414079177245/?cms_platform=android). On Android, open More options, then More, then Export chat. On iPhone, tap the group name, then Export chat. Choose Without media. You get [a text copy of every message with its date, time and sender](https://whatsanalyze.com/how-to-export-your-whatsapp-chat/). That guide says WhatsApp's help page once capped an export at the latest 40,000 messages without media, and the current page names no limit. A very busy chat may arrive short at the old end. View-once messages [aren't exported](https://faq.whatsapp.com/1180414079177245/?cms_platform=iphone).

2. **Upload the text file.** An iPhone export is a ZIP, so open it in Files and pull out the .txt. Claude takes [500MB a file in a chat](https://support.claude.com/en/articles/8241126-upload-files-to-claude). ChatGPT caps text files at [2 million tokens](https://help.openai.com/en/articles/8555545-file-uploads-faq). A few thousand messages is small beside both. Free-plan daily allowances are the part WE hasn't checked.

3. **Paste the prompt.**

*Go through this chat and list every promise or offer anyone made. For each, give the date, the sender, the message copied exactly as typed, and whether a later message shows it got done. Put the ones nobody confirmed at the top.*

4. **Search every quote.** Paste each quoted line into the find box in the file. A line that isn't there is one the machine made up. Bin it.

5. **Run it again in slices.** Liu and colleagues [found that models do worst with facts buried in the middle of a long input](https://aclanthology.org/2024.tacl-1.9/). So paste one month at a time and ask again. If a slice turns up a promise the whole-chat answer missed, believe the slice.

**Where it goes wrong**

It will count a thumbs-up as a promise. It will miss the "I'll see" that meant yes and the "Sure!" that meant no. Deleted messages are gone from the file. Check each date on a calendar before anyone gets blamed.

**Whose words these are**

You're handing other people's messages to a company. Do it with a chat you'd be happy to read aloud to the group. WhatsApp's own [Message Summaries](https://faq.whatsapp.com/876471037953289) keep the work inside the app, but they cover unread messages only, and the help page lists four languages. They'll catch you up. They won't tell you who promised the deposit.

Then send the ledger back to the group with the quotes attached. Somebody will reply with a thumbs-up. Put that in the ledger too.
