# Independent check of actionplan.json (checked 29 December 2026)

Method: WebFetch only (a small model's answers, not raw page text). Some pages came from stored copies dated October to December 2026. All 50 dashboard pages were opened.

## 1. Timelines
Web page and PDF extracted separately for all 50 rows. The file matches the PDF cell for all 50 rows (ignoring full stops). Web page differences:
- Row 2: web says "2024/2025 FY (Financial Year) to 2030/2031 FY (Financial Year)"; PDF and file say "24/25 FY to 2030/2031 FY".
- Row 24: web cell reads "Delivery timeline / End of 2024" (stray header text); PDF and file say "End of 2024".
- Rows 30-50: the web extraction shows trailing full stops on a number of cells; PDF and file have none.

## 2. Update-only count
20 confirmed: 7-12, 30-33, 36-44, 50. Borderline: 31 ("Update Autumn 2025. Ongoing thereafter") and 36 ("Ongoing, update in Autumn 2025") add an ongoing element. No other row is update-only (49 "Initially Summer 2025, then continuous" and 26-28 are not).

## 3. Dashboard status
Confirmed: 38 "Commitment Met"; 11 "In Progress" (11, 16, 19, 23, 27, 30, 37, 39, 41, 43, 49); row 24 no label. All 50 gov_status values match. The 14 update-only "Commitment Met" rows are confirmed (7, 8, 9, 10, 12, 31, 32, 33, 36, 38, 40, 42, 44, 50).

## 4. Dated claims and facts (rows with a problem)
- 1, substance: "The promised document exists" (a 10-year roadmap). Dashboard says "10 year plan"; the roadmap itself, as read by WebFetch, has no "10-year" wording about itself and runs to 2030+. Suggest: say the government calls it a 10-year plan, the document's targets run to 2030.
- 7-12, timeliness: "First [government] progress update on the National Data Library that WE found is dated 26 January 2026". Earlier government details exist: Spending Review, 11 June 2025, "creating a new National Data Library" (https://www.gov.uk/government/publications/spending-review-2025-document/spending-review-2025-html); One Year On says it was backed "with over £100 million at Spending Review 2025" (techUK, 25 June 2025, reports the same figure with the Industrial Strategy of 23 June). The Compute Roadmap (17 July 2025) links compute with the National Data Library, which bears on row 10; row 10's page also dates AIRRport to July 2025. All within Summer 2025. Suggest: rewrite; the "further details by Summer 2025" deadline appears met at a general level.
- 13, timeliness: "dates its first step to June 2025 without a day". The day is findable: gov.uk press release of 23 June 2025 announces the Creative Content Exchange (https://www.gov.uk/government/news/380-million-boost-for-creative-industries-to-help-drive-innovation-regional-growth-and-investment).
- 14, timeliness: "June 2025, without a day". Skills for Growth and Opportunity was published 2 June 2025 (https://www.gov.uk/government/publications/skills-england-skills-for-growth-and-opportunity); its digital sector assessment (dated June 2025) covers AI skills needs and gaps.
- 17, gov_update: "in consultation since October 2025". Page says "in consultation (October 2025)". Minor.
- 21, evidence: the Further evidence link (written statement 1815204) confirms the 23 June date only; it mentions neither AI workers nor visas. The dashboard page does not mention the Industrial Strategy. techUK reports the strategy includes a Global Talent Taskforce. Suggest: cite the strategy itself.
- 22, gov_update: Encode: AI for Science's 18 fellows are listed as if part of the Turing expansion; the page presents Encode as a separate programme. Minor.
- 26, gov_update: "public update, backed by £12.5 million". Wrong attribution: the £12.5m is "across the AI Capability Fund" and the Regulators' Pioneer Fund.
- 34, timeliness: "No date is given" (true of the dashboard). One Year On says "from January 2026" the government developed the AI Commercial Strategy (wording as returned by WebFetch). If that dates the strategy, it is after Summer 2025. Ambiguous; verify by eye.
- 35, timeliness: "names an event ... and no date". The event has a date: the Blueprint for Modern Digital Government, 21 January 2025, says the digital centre "has been set up" and will build on i.AI "to provide rapid prototyping" (https://www.gov.uk/government/publications/a-blueprint-for-modern-digital-government/a-blueprint-for-modern-digital-government-html). Eight days after the response.
- 46, timeliness: "Several tools are listed with dates from September 2025". Page also has a May 2025 hackathon and a Summer 2025 Minute pilot; row 45's hub launched 23 May 2025 and is one of the response's five quick wins (the others: open-sourcing 1-2 solutions, scaling a citizen-facing tool, mission hackathons, mission AI leads).
- 48, timeliness: "appointed in November 2025". NCC page (27 Nov 2025) announces the manufacturing champion, term starting 1 December 2025. Two financial services champions were announced 20 January 2026 (page does not say they are among the eight). Suggest: "announced in November 2025".
- 49, gov_update: "July 2025 plan ... supporting SME and manufacturing AI adoption". The page does not tie that plan's SME/manufacturing measures to AI.

Checked and supported: row 4 (30 April 2025 "formal qualifying process"; expressions of interest had opened earlier; five zones), row 9 (guidelines 19 January 2026), row 19 (5 November 2025), rows 3, 5, 6 (roadmap 17 July 2025, updated 23 April 2026), row 23 (£240m on 11 June 2025; consultation not launched and no statutory powers as of 30 November 2026), row 24 (17 December 2024; plan 13 January 2025; 3% of 11,520; more evidence), row 45 (23 May printed on dashboard), row 47 (23 June 2025).

## 5. Fairness (rows with a problem)
- 35: file "Insufficient evidence". Source: deliverable met at launch, 21 January 2025. Suggest "Delivered on time" (or "Already undertaken", since i.AI predates the plan).
- 46: file "Insufficient evidence". Dated quick wins inside Summer 2025 (hub 23 May; hackathon May; Minute open-sourced September 2025, inside astronomical summer). Suggest "Delivered on time", or "Partially delivered" (GOV.UK Chat testing was October 2025).
- 14: file "Insufficient evidence". Assessment published 2 June 2025 is inside spring on the file's own generous reading. Suggest "Delivered on time". (Late if spring means March-May.)
- 13: file "Insufficient evidence". Announced 23 June 2025, the same day the file treats as late in row 47. Suggest "Delivered late" for consistency, unless earlier "engagement with partners" (the actual promise) can be shown.
- 9: file "Delivered late". Timeline is "further details published by Summer 2025", which the NDL announcements of June 2025 appear to satisfy; the lateness is measured against the recommendation's guidelines, unlike other update-only rows. Suggest "No measurable commitment", noting guidelines came January 2026.
- 17: "No measurable commitment" is defensible, but the page has dated items before Autumn 2026 (colleges August 2025, Level 4 apprenticeship December 2025).
- 31: update-only row scored "Insufficient evidence" while similar rows are "No measurable commitment". Defensible (appointing leads is concrete) but say why.
- 33: defensible; row 50's page dates MoUs to February, June and July 2025, within the Summer 2025 update deadline.
- 48: "Delivered late" is reasonable (techUK: no champions yet on 25 June) but appointment dates for most of the eight are unknown; a June-September appointment of some cannot be ruled out. One Year On says the June strategy is "backed by 8 AI Sector Champions", undated.

"Delivered late" rows 1, 3, 5, 6, 47: no earlier publication found that would make them on time. Rows 5 and 6 have earlier activity (AI Energy Council April 2025; EuroHPC February 2025), but the promise was the compute strategy.
"No measurable commitment" rows 7, 8, 10, 11, 12, 30, 32, 36-44: category fair; see section 4 for the timeliness text on 7-12.
"Insufficient evidence" rows 16, 25, 26, 28, 34: category fair (34 subject to the date query).
All other rows (1-6, 15, 18-24, 27, 29, 45, 47, 49, 50): category fair.

## 6. Arithmetic
Confirmed by script: 18 No measurable commitment, 10 Insufficient evidence, 8 Delivered on time, 7 Delivered late, 4 Partially delivered, 2 Not yet due, 1 Already undertaken = 50. 38 Met split 12 / 9 / 8 / 7 / 2 confirmed.
If all suggestions in section 5 for rows 9, 13, 14, 35, 46 were taken (all to "Delivered on time" for 35 and 46): 19 / 6 / 11 / 7 / 4 / 2 / 1.

## Could not confirm
- Row 45 Further evidence blog (ai.gov.uk) failed to load. Burges Salmon (16 June 2025) shows the hub published by then.
- Industrial Strategy policy paper PDF failed to load; the digital sector plan PDF showed no publication date.
- Row 4: Culham private partner step (file already says unchecked).
- Verbatim wording generally, because of WebFetch.
