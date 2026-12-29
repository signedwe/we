import csv, json, re
RESP="https://www.gov.uk/government/publications/ai-opportunities-action-plan-government-response/ai-opportunities-action-plan-government-response"
D=lambda n:f"https://delivery.ai.gov.uk/{n}/"
ROAD="https://www.gov.uk/government/publications/uk-compute-roadmap/uk-compute-roadmap"
NDL="https://www.gov.uk/government/publications/national-data-library-progress-update-january-2026"
IS="https://questions-statements.parliament.uk/written-statements/1815204"
CAR="https://www.gov.uk/government/publications/curriculum-and-assessment-review-final-report"
HOC="https://researchbriefings.files.parliament.uk/documents/CBP-10003/CBP-10003.pdf"
AIGZ="https://www.gov.uk/government/news/investors-and-local-authorities-gear-up-as-ai-growth-zone-delivery-gathers-speed"
COPY="https://www.reedsmith.com/articles/uk-copyright-and-ai-report-the-opt-out-is-dead-but-what-comes-next/"
HUB="https://ai.gov.uk/blogs/introducing-the-ai-knowledge-hub-sharing-lessons-about-public-sector-ai/"
SR="https://www.gov.uk/government/publications/spending-review-2025-document/spending-review-2025-html"
SKILLS="https://www.gov.uk/government/publications/skills-england-skills-for-growth-and-opportunity"
BLUE="https://www.gov.uk/government/publications/a-blueprint-for-modern-digital-government/a-blueprint-for-modern-digital-government-html"
CCE="https://www.gov.uk/government/news/380-million-boost-for-creative-industries-to-help-drive-innovation-regional-growth-and-investment"
CHAMP="https://www.nccuk.com/insight-impact/hvm-catapult-technology-chief-to-drive-ai-adoption-in-uk-manufacturing/"
dash={int(r['n']):r for r in csv.DictReader(open('scripts/actionplan/dashboard.csv'))}
tl={1:"Spring 2025",2:"24/25 FY to 2030/2031 FY",3:"Spring 2025",4:"Spring 2025",5:"Spring 2025",6:"Spring 2025",13:"Spring 2025",14:"Spring 2025",15:"Autumn 2027",16:"Autumn 2026",17:"Autumn 2026",18:"Autumn 2026",19:"Autumn 2025",20:"Spring 2026",21:"Summer 2025",22:"Autumn 2026",23:"Spring 2025",24:"End of 2024",25:"Spring 2025",26:"Initially Spring 2025, but continuous thereafter",27:"Initially Spring 2025, but continuous thereafter",28:"Initially Spring 2025, but continuous thereafter",29:"Spring 2026",30:"Update in Autumn 2025",31:"Update Autumn 2025. Ongoing thereafter",32:"Update in Autumn 2025",33:"Update in Summer 2025",34:"Summer 2025",35:"At Digital Centre launch",36:"Ongoing, update in Autumn 2025",45:"Summer 2025",46:"Summer 2025",47:"Spring 2025",48:"Summer 2025",49:"Initially Summer 2025, then continuous",50:"Further details to be shared by Spring 2025"}
for n in range(7,13): tl[n]="Further details published by Summer 2025"
for n in range(37,45): tl[n]="Update in Autumn 2025"
resp={n:"Agree" for n in range(1,51)}; resp[13]=resp[21]="Partially agree"; resp[24]="No label: \"The government has launched a consultation.\""
# what the government said it would do (WE's paraphrase of the January 2025 response)
promise={1:"Publish a long-term compute strategy and a 10-year roadmap.",2:"Start a new supercomputing facility and set out how research compute will grow twentyfold.",3:"Set out mission-focused compute allocation in the compute strategy.",4:"Deliver the Culham zone with a private partner and set out how further zones will be chosen.",5:"Address sustainability and security of AI infrastructure in the compute strategy.",6:"Set out an approach to international compute partnerships in the compute strategy.",
7:"Explore how to take the recommendation forward, as part of the National Data Library.",8:"Explore how to take the recommendation forward, as part of the National Data Library.",9:"Explore how to take the recommendation forward, as part of the National Data Library.",10:"Explore how to take the recommendation forward, as part of the National Data Library.",11:"Explore how to take the recommendation forward, as part of the National Data Library.",12:"Explore how to take the recommendation forward, as part of the National Data Library.",
13:"Engage partners and industry to consider what role government could play.",14:"Skills England to assess the AI and digital skills gap and publish updates.",15:"Work with the Office for Students to support universities on AI courses.",16:"Scale up AI activities for girls and publish a plan on gender balance.",17:"Skills England to meet industry's digital and AI skills needs.",18:"Work with UKRI to explore whether a flagship scholarship can be set up.",19:"Take forward with Skills England, feeding into the Curriculum and Assessment Review.",20:"Consider how an internal headhunting capability could be achieved.",21:"Use the Industrial Strategy to set out how skilled AI workers will be attracted.",22:"Expand the Turing AI Fellowships by 2026/27.",23:"Confirm the institute's funding, consult on legislation, and make it a statutory body.",24:"A consultation on copyright and AI had been launched.",25:"Regulators to identify the AI capabilities they need ahead of the Spending Review.",26:"Sponsor departments to put safe AI innovation into their guidance to regulators.",27:"Identify priority sectors and pro-innovation measures such as sandboxes; update on progress by Summer 2025.",28:"Ask regulators to report publicly on AI innovation; update by Summer 2025.",29:"Prioritise funding for assurance research and explore growing the assurance market; public update by Spring 2025.",30:"Work with the Alan Turing Institute and UKRI on its role.",31:"Appoint an AI lead for each mission.",32:"Build a cross-government horizon-scanning and market-intelligence capability.",33:"Explore two-way partnerships with AI vendors and startups.",34:"Develop a framework for sourcing AI: build, buy or run a challenge.",35:"Provide a rapid prototyping capability in the new Digital Centre of Government.",36:"Build on existing work to hire outside AI talent.",37:"Build on i.AI's experimentation environment.",38:"Scope and understand options for faster, staged AI procurement.",39:"Scope the development of a scaling service.",40:"Scope options to improve AI procurement through national tenders.",41:"Learn from other countries and explore options for a shared tech stack.",42:"Commit to interoperable, reusable, open-source code where appropriate.",43:"Procure smartly from the AI ecosystem.",44:"Scope options to use digital government infrastructure for innovators.",45:"Pilot the AI Knowledge Hub.",46:"Deliver quick wins: open-source pilots, a citizen-facing tool, hackathons, the hub, mission leads.",47:"Use the Industrial Strategy to identify where industry can adopt AI.",48:"Identify leaders with sector expertise to drive adoption.",49:"Work with devolved and local government; add AI goals to Local Growth Plans.",50:"Create a new function to partner with AI companies; details by Spring 2025."}
G="on the government's own account"
# category, timeliness note, substance note, extra evidence
A={
1:("Delivered late","The UK Compute Roadmap was published on 17 July 2025. Spring had ended on any reading.","The document exists. The government calls it a 10-year plan. Recommendations 3, 5 and 6 are marked met on the strength of the same document.",[ROAD]),
2:("Not yet due","The timeline runs to the 2030/31 financial year.","Under way "+G+": Isambard-AI launched in July 2025.",[]),
3:("Delivered late","Rests on the Compute Roadmap, 17 July 2025.","The recommendation asked for programme directors with autonomy. The promise was allocation plans in the strategy, and the dashboard reports allocation shares.",[ROAD]),
4:("Delivered on time","The process for choosing further zones opened on 30 April 2025.","Five zones named "+G+". The promise to begin choosing a private partner for Culham in spring 2025 has not been checked.",[AIGZ]),
5:("Delivered late","Rests on the Compute Roadmap, 17 July 2025.","WE has not checked how far the roadmap deals with sustainability and security.",[ROAD]),
6:("Delivered late","Rests on the Compute Roadmap, 17 July 2025.","The dashboard lists partnerships with the EU, France, the Netherlands, the US and Canada.",[ROAD]),
7:("No measurable commitment","The deadline was for further details, by Summer 2025. The Spending Review of 11 June 2025 announced the library and money for it. The first progress update WE found is dated 26 January 2026.","The recommendation asked for five datasets, identified rapidly. The dashboard says more than five are offered, with the first new ones arriving in summer 2026.",[SR,NDL]),
8:("No measurable commitment","The deadline was for further details, by Summer 2025. The Spending Review of 11 June 2025 announced the library and money for it. The first progress update WE found is dated 26 January 2026.","An open call for data proposals in January 2026, "+G+".",[SR,NDL]),
9:("No measurable commitment","The deadline was for further details, by Summer 2025. The Spending Review of 11 June 2025 announced the library and money for it. The first progress update WE found is dated 26 January 2026.","Guidelines for making government datasets ready for AI were published on 19 January 2026. This row produced the thing the recommendation asked for.",[SR,NDL]),
10:("No measurable commitment","The deadline was for further details, by Summer 2025. The Spending Review of 11 June 2025 announced the library and money for it. The first progress update WE found is dated 26 January 2026.","Data facilities are due in August 2026 and 2027, "+G+".",[SR,NDL]),
11:("No measurable commitment","The deadline was for further details, by Summer 2025. The Spending Review of 11 June 2025 announced the library and money for it. The first progress update WE found is dated 26 January 2026.","The government's own label is In Progress. Funding details were due in spring 2026.",[SR,NDL]),
12:("No measurable commitment","The deadline was for further details, by Summer 2025. The Spending Review of 11 June 2025 announced the library and money for it. The first progress update WE found is dated 26 January 2026.","A pilot and a consultation, "+G+".",[SR,NDL]),
13:("Insufficient evidence","A licensing marketplace was announced on 23 June 2025, three days after spring ended on the generous reading. The promise was only to engage partners, and earlier talks would not show on the page.","A licensing marketplace was announced and a pilot began in January 2026. The recommendation asked for a copyright-cleared dataset licensed at scale.",[CCE]),
14:("Delivered on time","Skills England published its assessment on 2 June 2025. That is inside spring on the generous reading and outside it if spring ends in May.","Several skills assessments have followed, "+G+".",[SKILLS]),
15:("Not yet due","The timeline is Autumn 2027. The government already counts it as met.","A fund launched in January 2026; first students start in autumn 2027.",[]),
16:("Insufficient evidence","The deadline, Autumn 2026, has passed since the dashboard was written. WE has not found a later account.","The government's own label was In Progress.",[]),
17:("No measurable commitment","The promise names no deliverable to check against the date.","Apprenticeships and college announcements listed, "+G+".",[]),
18:("Delivered on time","Applications opened in January 2026, ahead of the Autumn 2026 deadline, "+G+".","The promise was to explore whether a scheme could be set up. A scheme was set up. Whether it is on the scale the recommendation named, WE has not checked.",[]),
19:("Partially delivered","The Curriculum and Assessment Review reported on 5 November 2025, inside the deadline.","The government marks this In Progress itself, which is more modest than WE would have been on the date alone.",[CAR]),
20:("Delivered on time","Counted as met in January 2026, ahead of a Spring 2026 deadline.","The promise was to consider it. A sourcing team was set up, "+G+".",[]),
21:("Delivered on time","The Industrial Strategy was published on 23 June 2025.","The government only partly agreed with this one and pointed to existing visa routes.",[IS]),
22:("Delivered on time","New fellowships launched from July 2025, ahead of the Autumn 2026 deadline, "+G+".","WE has not checked the numbers against the earlier scheme.",[]),
23:("Partially delivered","Funding of £240 million was announced at the Spending Review on 11 June 2025. The consultation on legislation had not been launched by 30 November 2026.","Funded. Not consulted on. Not made a statutory body. The government's own label is In Progress.",[HOC]),
24:("Already undertaken before publication","The consultation opened on 17 December 2024. The plan was published on 13 January 2025.","The reform itself has not happened. Three per cent of responses backed the government's preferred option, and it now proposes to gather more evidence. The dashboard shows no status for this row.",[COPY]),
25:("Insufficient evidence","WE found nothing dated on regulators identifying their needs in spring 2025.","Money followed: a £3.6 million fund in September 2025, "+G+".",[]),
26:("Insufficient evidence","The earliest step WE's reading of the dashboard shows is October 2025. That reading was a summary, so an earlier step may exist.","Letters to 19 regulators in January 2026, "+G+".",[]),
27:("Partially delivered","The promised update on progress by Summer 2025: the one the dashboard names is dated October 2025.","The government's own label is In Progress.",[]),
28:("Insufficient evidence","Regulators' publications from May and June 2025 are listed; the government's letter asking for annual reports is dated January 2026.","The recommendation said require. The promise said request.",[]),
29:("Delivered on time","Scored against the timeline column, Spring 2026. The text of the same row promises a public update by Spring 2025.","An assurance roadmap was published in September 2025, "+G+".",[]),
30:("No measurable commitment","The deadline was for an update, in Autumn 2025.","The government's own label is In Progress.",[]),
31:("Insufficient evidence","AI leads appointed for every mission, "+G+". No date is given.","This is a concrete thing and it is reported done.",[]),
32:("No measurable commitment","The deadline was for an update, in Autumn 2025.","A scan team set up, "+G+".",[]),
33:("No measurable commitment","The deadline was for an update, in Summer 2025.","Agreements with four AI companies listed, "+G+".",[]),
34:("Insufficient evidence","A sourcing model is described. No date is given.","A framework exists, "+G+".",[]),
35:("Delivered on time","The timeline was the launch of the Digital Centre. A government paper of 21 January 2025 says the centre had been set up and would build on i.AI for rapid prototyping.","The capability is an existing team, i.AI, which predates the plan.",[BLUE]),
36:("No measurable commitment","The deadline was for an update, in Autumn 2025.","A pay framework and fellowships listed, "+G+".",[]),
37:("No measurable commitment","The deadline was for an update, in Autumn 2025.","The government's own label is In Progress.",[]),
38:("No measurable commitment","The deadline was for an update, in Autumn 2025.","A three-phase tender process launched, "+G+".",[]),
39:("No measurable commitment","The deadline was for an update, in Autumn 2025.","The government's own label is In Progress.",[]),
40:("No measurable commitment","The deadline was for an update, in Autumn 2025.","One national tender launched in October 2025 and another promised, "+G+".",[]),
41:("No measurable commitment","The deadline was for an update, in Autumn 2025.","The government's own label is In Progress.",[]),
42:("No measurable commitment","The deadline was for an update, in Autumn 2025.","The recommendation said mandate. The promise said commit, where appropriate. Several tools were open-sourced, "+G+".",[]),
43:("No measurable commitment","The deadline was for an update, in Autumn 2025.","The government's own label is In Progress.",[]),
44:("No measurable commitment","The deadline was for an update, in Autumn 2025.","Mandatory e-invoicing from April 2029 is the main item listed.",[]),
45:("Delivered on time","The hub launched on 23 May 2025, before the Summer 2025 deadline.","Early, and the thing that was promised.",[HUB]),
46:("Partially delivered","Of the five quick wins promised by Summer 2025, the Knowledge Hub launched on 23 May 2025 and a hackathon ran that month. A meeting tool was open-sourced in September. Testing of the citizen-facing tool is dated October 2025.","Most of the list arrived inside the deadline, "+G+".",[]),
47:("Delivered late","The Industrial Strategy was published on 23 June 2025, three days after spring ended on the most generous reading.","Published, and it names AI as a frontier technology.",[IS]),
48:("Delivered late","At least one of the eight champions was announced in November 2025. The deadline was Summer 2025. WE has not found the dates of the others.","Eight champions appointed, "+G+".",[CHAMP]),
49:("Partially delivered","The timeline was open-ended after Summer 2025.","The government's own label is In Progress.",[]),
50:("Delivered on time","The Sovereign AI Unit was set up in spring 2025, "+G+".","The deadline was only for details. A unit was created and has made awards. This is more than the timeline promised.",[]),
}
FIX={17:[('have been in consultation since October 2025','were put out to consultation in October 2025')],26:[(", backed by £12.5 million,",'')],49:[(', supporting SME and manufacturing AI adoption','')]}
OUT_BASIS={1,3,4,5,6,9,19,21,23,24,45,47,48,7,8,10,11,12,13,14,35}
rows=[]
for n in range(1,51):
    d=dash[n]; cat,tn,sn,ev=A[n]
    for a,b in FIX.get(n,[]):
        assert a in d['update_summary'], (n,a); d['update_summary']=d['update_summary'].replace(a,b)
    rec=re.sub(r'\s*\[[^\]]*\]\s*','',d['recommendation_text']).strip()
    rec=re.sub(r'\s*\(page[^)]*\)?\s*$','',rec).strip()
    rec=re.sub(r'^(SCAN|PILOT|SCALE) - ','',rec)
    if n==32: rec="Build a cross-government capability to scan the technical horizon and the market for AI."
    rows.append({"n":n,"section":d['section'],"recommendation":rec,"response":resp[n],"promise":promise[n],"timeline":tl[n],
      "update_only": ('pdate' in tl[n] or 'Further details' in tl[n]),
      "gov_status": d['status_as_printed'] if 'none' not in d['status_as_printed'] else "No status shown",
      "gov_update": d['update_summary'],"category":cat,"timeliness":tn,"substance":sn,
      "basis":"Checked against a source outside the two government documents" if n in OUT_BASIS else "The government's response and dashboard only",
      "evidence":[{"label":"Government response, January 2025","url":RESP},{"label":f"Government dashboard, recommendation {n}","url":D(n)}]+[{"label":"Further evidence","url":u} for u in ev],
      "checked":"2026-12-29"})
json.dump(rows,open('src/_data/actionplan.json','w'),indent=1,ensure_ascii=False)
w=csv.writer(open('src/static/data/ai-action-plan.csv','w',newline=''))
keys=["n","section","recommendation","response","promise","timeline","update_only","gov_status","gov_update","category","timeliness","substance","basis","checked"]
w.writerow(keys+["evidence"])
for r in rows: w.writerow([r[k] for k in keys]+[" | ".join(e['url'] for e in r['evidence'])])
from collections import Counter
c=Counter(r['category'] for r in rows); print(c, sum(c.values()))
met=[r for r in rows if r['gov_status']=="Commitment Met"]; print(len(met), Counter(r['category'] for r in met))
print('update rows met', sum(1 for r in met if r['update_only']), 'of', sum(1 for r in rows if r['update_only']))
print([ (r['n'],r['recommendation'][:60]) for r in rows if '[' in r['recommendation'] or len(r['recommendation'])<25])
