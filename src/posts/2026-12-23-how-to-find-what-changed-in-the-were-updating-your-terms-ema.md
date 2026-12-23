---
title: "How To Find What Changed in the 'We're Updating Your Terms' Email, With AI Running a Real Diff, Before the 30 Days Run Out"
date: 2026-12-23T07:38:03.220492+00:00
layout: post.njk
tags: [rules, power, machines]
description: "Providers must give a month's notice of a worse deal and let you leave free. Find the change by having an AI write a real diff of old and new terms, then explain it."
search_title: "Compare old and new contract terms with AI: spot what changed"
form: how_to
form_label: "how to"
how_to_kind: useful
sources:
  - title: "Ofcom guidance under General Condition C1 (contract requirements)"
    url: "https://www.ofcom.org.uk/siteassets/resources/documents/consultations/uncategorised/7773-review-general-conditions/associated-documents/guidance-under-general-conditions-c1-contract-requirements.pdf?v=322037"
  - title: "MoneySavingExpert: Mobile and broadband providers to make it easier for users to cancel under new rules"
    url: "https://www.moneysavingexpert.com/news/2022/06/ofcom-changes-to-mobile-and-broadband-contracts/"
  - title: "ACL Findings 2024: thematic summaries of changes between document versions"
    url: "https://aclanthology.org/2024.findings-acl.190.pdf"
  - title: "Claude for Data Analysis guide, quoting Anthropic's help centre on code execution"
    url: "https://agentscamp.com/guides/analytics/claude-for-data-analysis"
  - title: "Upload files to Claude (Anthropic help centre)"
    url: "https://support.claude.com/en/articles/8241126-upload-files-to-claude"
  - title: "Uploading files, audio, and videos to ChatGPT (OpenAI help centre)"
    url: "https://help.openai.com/en/articles/8555545-file-uploads-faq"
  - title: "Clause-Level Diffs Without the Summary (Word compare and deterministic diff first)"
    url: "https://theaicommand.com/learning-hub/compare-document-versions-clause-level-diff"
  - title: "Leaving mobile contract without termination fees"
    url: "https://www.lawyerdestroyer.ai/consumer/leaving-mobile-contract-without-termination-fees/"
voices:
  - thinker: "telecoms complaints adviser (imaginary)"
    kind: "practitioner"
    lived: ""
    argument: "Half the time the change sits in a line on the bill or the email's third paragraph, so the notice goes into the upload with the terms. The other trap is the clock. People find the clause on day 29 and ring on day 31."
---

Your broadband provider can make your deal worse, and you can leave without a penalty when it does. You get about a month to use that right.

Ofcom's guidance says a provider must give [at least a month's notice](https://www.ofcom.org.uk/siteassets/resources/documents/consultations/uncategorised/7773-review-general-conditions/associated-documents/guidance-under-general-conditions-c1-contract-requirements.pdf?v=322037) of a change that hurts you, and the exit window should be 30 days or more. When the wider rules began on 17 June 2022, [MoneySavingExpert reported](https://www.moneysavingexpert.com/news/2022/06/ofcom-changes-to-mobile-and-broadband-contracts/) that they cover changes that don't benefit you, such as a dearer paper bill.

The notice comes as an email: "we're updating our terms." A long PDF sits under the button. The month runs from the date on that email, opened or not.

**By the end you'll have** a one-page list of every sentence added, cut or changed, each marked by what it means for your wallet, plus a date for the fridge. Free, about ten minutes.

**The method.** A 2024 [ACL Findings paper](https://aclanthology.org/2024.findings-acl.190.pdf) on summarising changes between document versions describes models missing real edits and inventing ones nobody made. A model that reads two contracts and reports the changes is guessing fluently. So the assistant writes a small program, and the program does the comparing. The model then explains each line the program prints. [Code execution is on every Claude plan](https://agentscamp.com/guides/analytics/claude-for-data-analysis), free included, going by that guide's quote of Anthropic's help centre.

**1. Collect three documents.** The notice email, since the new price and the start date often sit there and nowhere else. The new terms. The old terms, usually a PDF in your welcome email. If both sets are Word files, [Word's own Compare](https://theaicommand.com/learning-hub/compare-document-versions-clause-level-diff) does the diff free, and the assistant can then say what each change costs you.

**2. Put all three in one chat.** Claude's [help page on uploads](https://support.claude.com/en/articles/8241126-upload-files-to-claude) lists PDF and Word among the types it takes. ChatGPT's free plan allows [three uploads a day](https://help.openai.com/en/articles/8555545-file-uploads-faq), which three documents use up.

**3. Paste this:**

*Write and run a Python script that splits the old and new terms into sentences, ignores line breaks, and prints every sentence added, deleted or changed, with a count. Report only what the script prints. Then give me one plain line on each: costs me more, takes something away, harmless, or helps me.*

**4. Audit it.** Ask for the counts. Pick the two biggest changes and search for their words in both PDFs yourself. Deletions are the hardest to catch, because a deleted sentence leaves nothing on the page to catch your eye.

**5. Count 30 days from the notice.** Write the end date down. Whether to leave is your call.

**Where it goes wrong.** PDFs reflow, so every line can look changed unless the script ignores line breaks. A scan has no text to compare. A rise spelled out at signing may [not open the exit](https://www.lawyerdestroyer.ai/consumer/leaving-mobile-contract-without-termination-fees/), according to that site's reading of Ofcom. This covers phone, broadband and landline. Gyms and streaming services follow other rules. WE has read all of this and not done it.

**Last word, from an imaginary telecoms complaints adviser.** Half the time the change sits in a line on the bill or the email's third paragraph, so the notice goes in with the terms. And dates catch people. They find the clause on day 29 and ring on day 31.
