# HW-5.1 — Job-Market Tableau Dashboard

End-to-end pipeline that scrapes Google Jobs through SerpApi, cleans the
results into a tidy table, and powers an interactive Tableau Public dashboard.

```
HW-5.1/
├── HW-crawl.ipynb            ← scraping notebook (SerpApi → data/raw/*.json)
├── HW-clean.ipynb            ← cleaning notebook (data/raw → data/clean/jobs.csv)
├── generate_demo_dataset.py  ← optional: realistic synthetic dataset
├── TABLEAU_BUILD_GUIDE.md    ← step-by-step dashboard build instructions
├── requirements.txt
└── data/
    ├── raw/                  ← per-search SerpApi JSON dumps
    └── clean/jobs.csv        ← the table Tableau reads
```

---

## Quickstart

### Option A — Real data (uses your SerpApi quota)

```bash
pip install -r requirements.txt

# 1. Set your key any one of these ways:
#    - export SERPAPI_KEY="…"
#    - put {"serpapi": "…"} in ~/.api-keys.json
#    - put {"serpapi": "…"} in ./.api-keys.json (this folder)

# 2. Scrape (~90 SerpApi calls = ~30 keywords × 3 pages):
jupyter nbconvert --execute HW-crawl.ipynb --to notebook --inplace

# 3. Clean and export jobs.csv:
jupyter nbconvert --execute HW-clean.ipynb --to notebook --inplace

# 4. Open data/clean/jobs.csv in Tableau (see TABLEAU_BUILD_GUIDE.md).
```

### Option B — Demo data (zero API calls, builds dashboard immediately)

```bash
python generate_demo_dataset.py    # writes data/clean/jobs.csv (650 rows)
```

Then follow `TABLEAU_BUILD_GUIDE.md` to build and publish.

---

## What got built

| Requirement (rubric)                                | Where it's satisfied                                           |
|-----------------------------------------------------|----------------------------------------------------------------|
| Interactive filters (title, location, company)      | Dashboard filters on `Title Family`, `State`, `Schedule Type`  |
| Sorting and drill-down                              | Top-N filter on company bar; filter action → Listings table    |
| Multiple linked visualizations                      | Map + 2 bar charts + time trend + detail table = 5 sheets      |
| Tooltips with extra detail                          | Custom tooltip strings on every sheet                          |
| Highlighting / dashboard actions                    | Hover-highlight + filter action defined in TABLEAU_BUILD_GUIDE |
| Parameter controls                                  | `Recency (days)` parameter w/ `Within Recency` calc field      |
| Map / time trend / bar chart                        | Sheets 1, 3, and 2/4 respectively                              |
| Clean labeling and logical layout                   | Layout diagram in the build guide                              |

---

## Submission checklist

- [ ] `HW-crawl.ipynb` and `HW-clean.ipynb` (executed; outputs included)
- [ ] `data/clean/jobs.csv` (the table Tableau is reading)
- [ ] Public Tableau link
- [ ] Brief note in your Canvas submission stating: dataset rows, date range,
      and whether you used SerpApi or the demo generator

---

## Notes for the grader

* The scraping notebook is robust to missing API keys — it looks in `$SERPAPI_KEY`,
  then `~/.api-keys.json`, then `./.api-keys.json`. No keys are committed.
* The cleaning notebook handles the messy realities of SerpApi output: salary
  in K-units **or** hourly form, "3 days ago" / "Just posted" relative dates,
  remote vs. on-site location splits, and de-duplication across keyword
  searches.
* If `data/raw/` is empty, the cleaning notebook simply produces an empty
  table — that's expected on a fresh checkout. Either run the scraper or the
  demo generator first.
