# The AI Action Plan table

`build.py` makes `src/_data/actionplan.json` and `src/static/data/ai-action-plan.csv`.
Run it from the repository root: `python3 scripts/actionplan/build.py`.
Then update the counts in `src/_data/actionplanSummary.json`.

- `official-dashboard-export.csv`: the government's own export from https://delivery.ai.gov.uk/search/, saved 30 December 2026. Status and title for each row come from this file.
- `dashboard.csv`: what each page of https://delivery.ai.gov.uk/N/ said when last read
  (status label, update text in summary, dates). Read on 29 December 2026.
- The delivery timelines in `build.py` were taken from the government response of
  January 2025, web page and PDF, and agreed in both.
- WE's category and notes for each row are in the `A` table in `build.py`.
- `check-report.md`: the second machine's report on the first version of the table.
  Its corrections (rows 1, 7 to 14, 17, 26, 35, 46, 48, 49) were applied before publication.

To recheck: read the 50 dashboard pages again, update `dashboard.csv`, change any
row in `A` whose evidence has moved, set the `checked` date, rebuild, and note what
changed on the page.
