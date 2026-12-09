---
title: "How To Read Your Council's Payments Over £500, With AI Turning the Spreadsheet Into Twenty Lines, This Weekend"
date: 2026-12-09T00:55:47.598212+00:00
layout: post.njk
tags: [power, rules, machines]
description: "Your council must publish every payment over £500. Almost nobody opens the file. A free AI assistant with code turned on can turn it into your council's top twenty payees in an afternoon, and flag whi"
search_title: "Council spending over £500: read it with AI in an afternoon"
form: how_to
form_label: "how to"
how_to_kind: useful
sources:
  - title: "Local government transparency code 2015 - GOV.UK"
    url: "https://www.gov.uk/government/publications/local-government-transparency-code-2015/local-government-transparency-code-2015"
  - title: "Lambeth: Expenditure over £500"
    url: "https://www.lambeth.gov.uk/about-council/transparency-open-data/financial-information/expenditure-over-ps500"
  - title: "Council expenditure over £500 (Stafford Borough Council)"
    url: "https://staffordbc.gov.uk/invoices"
  - title: "Local Government Transparency Code (Hartlepool)"
    url: "https://www.hartlepool.gov.uk/info/20004/council_and_democracy/430/local_government_transparency_code"
  - title: "Upload files to Claude"
    url: "https://support.claude.com/en/articles/8241126-upload-files-to-claude"
  - title: "Uploading files and audio to ChatGPT"
    url: "https://help.openai.com/en/articles/8555545-file-uploads-faq"
  - title: "How to Analyze CSV and Spreadsheet Data with Claude"
    url: "https://claudekit.app/blog/analyze-csv-spreadsheet-data-with-claude"
  - title: "How to Clean and Deduplicate a CSV with ChatGPT and Verify the Counts"
    url: "https://www.datastudios.org/post/how-to-clean-and-deduplicate-a-messy-csv-with-chatgpt-check-row-counts"
  - title: "Birmingham spending over £500: £1.74bn to 3,745 suppliers, searchable"
    url: "https://whereyourmoneygoes.co.uk/councils/spending-over-500/birmingham/"
  - title: "GitHub - moyalanurag-collab/council-spending-dashboard"
    url: "https://github.com/moyalanurag-collab/council-spending-dashboard"
  - title: "GitHub - Vyshnaviy0809/uk-council-spend"
    url: "https://github.com/Vyshnaviy0809/uk-council-spend"
voices:
  - thinker: "council finance officer"
    kind: "practitioner"
    lived: ""
    argument: "The description column is typed by whoever raised the order. They were usually in a hurry. So a blank means blank. The same supplier twice in a fortnight is often a deposit and a balance. Or it's a credit note and a rebill. Nobody here minds being asked. Give the row number when you do. A question about why something was paid twice gets a worse reply than a question about what a line is for. The file can't say whether the work was any good. It only says someone was paid."
---

Your council has to publish every big payment it makes, and almost nobody has ever opened the file.

Say the pothole outside your house has been filled three times since March. Somewhere there's a line saying who got paid for that and what the council called it. By the end of this you'll have your council's twenty biggest payees on one page. You'll also have a short list of lines worth asking about. It's free and takes an afternoon. The data is public, so nothing private goes into the chat.

**Why a machine.** English councils [must publish each item of spending over £500](https://www.gov.uk/government/publications/local-government-transparency-code-2015/local-government-transparency-code-2015) at least quarterly. One tracking site counts [101,159 Birmingham payments in a year](https://whereyourmoneygoes.co.uk/councils/spending-over-500/birmingham/). Nobody reads that by eye. An Excel pivot table can do the totals. The assistant also tidies the names and answers your next question in plain English.

**1. Find the file.** Search your council's name plus spending over £500. [Lambeth's](https://www.lambeth.gov.uk/about-council/transparency-open-data/financial-information/expenditure-over-ps500) come as CSV or XLS. [Some councils publish monthly](https://staffordbc.gov.uk/invoices). Download the last four. [Hartlepool says](https://www.hartlepool.gov.uk/info/20004/council_and_democracy/430/local_government_transparency_code) its data can be re-used under the Open Government Licence. Check your own council's page for its terms.

**2. Pick the assistant.** Claude takes CSV from the plus button. [XLSX needs code execution switched on](https://support.claude.com/en/articles/8241126-upload-files-to-claude) under Settings, then Capabilities. ChatGPT [caps spreadsheets at about 50 MB, and free users get three uploads a day](https://help.openai.com/en/articles/8555545-file-uploads-faq). Make the tool run code. One account warns that without it [you may get a confident, wrong sum](https://claudekit.app/blog/analyze-csv-spreadsheet-data-with-claude). ChatGPT shows its code under [View Analysis](https://www.datastudios.org/post/how-to-clean-and-deduplicate-a-messy-csv-with-chatgpt-check-row-counts).

**3. Send this first.**

*Before you answer anything, list the columns, the row count and the date range. Flag total or blank rows. Then list the 20 suppliers paid most. Merge spelling variants and show me every merge. Show your code.*

**4. Then get nosy.** Ask for every payment that mentions your road, park or library. Ask which supplier grew most from the first quarter to the last. Ask for the same supplier and the same amount within fourteen days, as a table with row numbers.

**5. Check five rows yourself.** Take the row numbers. Search the file for them. See whether the assistant told the truth.

**Where it goes wrong.** The file isn't the council's whole spending. One analyst's [project on payments over £500](https://github.com/moyalanurag-collab/council-spending-dashboard) notes it leaves out payroll and smaller invoices. Some names are blank on purpose. Stafford [redacts payees who are private individuals](https://staffordbc.gov.uk/invoices). Lambeth [leaves out social care direct payments](https://www.lambeth.gov.uk/about-council/transparency-open-data/financial-information/expenditure-over-ps500). Names get mangled too. One analyst cleaning Liverpool's file found [the same supplier spelled several ways, with names cut at 35 characters](https://github.com/Vyshnaviy0809/uk-council-spend). That's why step 3 makes the machine show its merges. A big payment is often [a routine instalment on a contract tendered openly](https://whereyourmoneygoes.co.uk/councils/spending-over-500/birmingham/). A repeat payment is a question, never a finding.

WE has read all this and not done it. Everything here comes from the documentation and other people's accounts.

Pick the biggest line, find it on a map, and go and stand next to whatever it paid for.
