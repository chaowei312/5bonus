# HW-5.1 Tableau Dashboard — Build Guide

This guide walks you from `data/clean/jobs.csv` to a published Tableau Public
dashboard that satisfies every item on the rubric.

> **Time budget:** ~30 minutes if you follow it linearly.

---

## 0. Connect to the data

1. Open **Tableau Public Desktop** (free download).
2. **Connect → To a File → Text File** → choose `data/clean/jobs.csv`.
3. On the **Data Source** tab, confirm field types:

| Field             | Type      | Role      |
|-------------------|-----------|-----------|
| `search_keyword`  | String    | Dimension |
| `title`           | String    | Dimension |
| `company`         | String    | Dimension |
| `city`            | String    | Dimension |
| `state`           | String    | Dimension (Geographic Role → **State/Province**) |
| `state_name`      | String    | Dimension (Geographic Role → **State/Province**) |
| `is_remote`       | Boolean   | Dimension |
| `work_from_home`  | Boolean   | Dimension |
| `schedule_type`   | String    | Dimension |
| `posted_date`     | Date      | Dimension |
| `posted_age_days` | Number    | Measure   |
| `salary_low` / `salary_high` / `salary_mid` | Number | Measure |
| `description`     | String    | Dimension |
| `via`             | String    | Dimension |

> **Important:** click the globe-icon next to `state` and choose
> **Geographic Role → State/Province (United States)**. This unlocks the map view.

---

## 1. Calculated fields (create these once, in this order)

Right-click in the data pane → **Create → Calculated Field**.

### 1a. `Salary Bucket` (string, used for grouping in the bar chart)

```text
IF ISNULL([Salary Mid]) THEN "Unknown"
ELSEIF [Salary Mid] < 80000  THEN "<$80K"
ELSEIF [Salary Mid] < 120000 THEN "$80K–$120K"
ELSEIF [Salary Mid] < 160000 THEN "$120K–$160K"
ELSEIF [Salary Mid] < 200000 THEN "$160K–$200K"
ELSEIF [Salary Mid] < 250000 THEN "$200K–$250K"
ELSE ">$250K"
END
```

### 1b. `Title Family` (string, condenses noisy job titles into a clean dimension)

```text
IF CONTAINS(LOWER([Title]), "machine learning") OR CONTAINS(LOWER([Title]), "ml ") THEN "Machine Learning"
ELSEIF CONTAINS(LOWER([Title]), "data scientist") THEN "Data Scientist"
ELSEIF CONTAINS(LOWER([Title]), "data analyst") THEN "Data Analyst"
ELSEIF CONTAINS(LOWER([Title]), "data engineer") THEN "Data Engineer"
ELSEIF CONTAINS(LOWER([Title]), "data architect") THEN "Data Architect"
ELSEIF CONTAINS(LOWER([Title]), "research scientist") OR CONTAINS(LOWER([Title]), "applied scientist") THEN "Research/Applied Scientist"
ELSEIF CONTAINS(LOWER([Title]), "ai ") OR CONTAINS(LOWER([Title]), "artificial intelligence") THEN "AI Specialist"
ELSEIF CONTAINS(LOWER([Title]), "nlp") THEN "NLP Engineer"
ELSEIF CONTAINS(LOWER([Title]), "computer vision") THEN "Computer Vision"
ELSEIF CONTAINS(LOWER([Title]), "deep learning") THEN "Deep Learning"
ELSEIF CONTAINS(LOWER([Title]), "quant") THEN "Quantitative"
ELSEIF CONTAINS(LOWER([Title]), "bi ") OR CONTAINS(LOWER([Title]), "business intelligence") THEN "BI Analyst"
ELSEIF CONTAINS(LOWER([Title]), "robotic") THEN "Robotics"
ELSEIF CONTAINS(LOWER([Title]), "statistician") THEN "Statistician"
ELSEIF CONTAINS(LOWER([Title]), "manager") THEN "Manager / Lead"
ELSEIF CONTAINS(LOWER([Title]), "consultant") THEN "Consultant"
ELSE "Other"
END
```

### 1c. `Recency Window` (integer, days; used by the parameter)

Create the **parameter** first:
* Name: `Recency (days)`
* Data type: **Integer**
* Allowable values: **List** → `7, 14, 30, 60, 90, 9999` (label `9999` as "All time")
* Current value: `30`

Then the calculated field:

```text
[Posted Age Days] <= [Recency (days)]
```

Name it `Within Recency`.

### 1d. `Job Count` (just for cleaner pill names, optional)

```text
COUNT([Job Id])
```

---

## 2. Build the four worksheets

Apply this filter to **every** sheet:
* Drag `Within Recency` to **Filters** → keep `True`.

That single parameter then drives recency on the entire dashboard.

### Sheet 1 — `Map: Job Density by State`

* **Marks card → Map**.
* Drag `state` to **Detail**.
* Drag `Number of Records` to **Color**, then change to **count of `Job Id`**.
* Edit Colors → choose a **Sequential** palette (e.g. *Blue Light*).
* Tooltip:
  ```
  <state_name>
  Listings: <SUM(Number of Records)>
  Avg salary: <AVG([Salary Mid])> 
  Top company: <ATTR([Company])>
  ```
  *(use the Tableau tooltip insert dropdown to inject the fields)*
* Show **Color** legend.
* Title: **"Where the jobs are"**.

### Sheet 2 — `Bar: Top Companies (filtered)`

* Columns: `CNT(Job Id)`
* Rows: `Company` → sort descending → keep **Top 15**.
  (Filter shelf → `Company` → **Top** tab → By field → Top 15 by `CNT(Job Id)`.)
* Marks card type: **Bar**.
* Color by `AVG(Salary Mid)` (Sequential, e.g. *Orange*).
* Add data labels (Label → Show mark labels → end of bar).
* Tooltip should show: company, listings, avg / median salary, top role.
* Title: **"Top 15 hiring companies"**.

### Sheet 3 — `Trend: Postings over time`

* Columns: `DAY(posted_date)` (continuous, green pill).
* Rows: `CNT(Job Id)`.
* Marks: **Line**, then duplicate `CNT(Job Id)` to a second axis as a **Bar** with low opacity for visual depth (optional polish).
* Add `Title Family` to **Color** so each role family is its own line.
* Use a 7-day moving-average reference line: Analytics pane → **Reference Line → Average Line → per Cell**.
* Title: **"Posting velocity"**.

### Sheet 4 — `Salary distribution`

* Columns: `Salary Bucket` (sort manually in this order: `<$80K`, `$80K–$120K`, …).
* Rows: `CNT(Job Id)`.
* Color by `Title Family`.
* Stacked bar chart (default).
* Tooltip: bucket, role family, count, share of total.
* Title: **"Salary band by role family"**.

### (Bonus) Sheet 5 — `Detail: Listings table`

A row-level table the user can drill down to from any other sheet via dashboard
actions:

* Columns: nothing (we're using text marks).
* Rows: `Title`, `Company`, `Location`, `Posted Date`, `Salary Text`.
* Marks → **Text**.
* Add `Salary Mid` as **Color** (sequential).
* Title: **"Job postings"**.

---

## 3. Build the dashboard

1. **Dashboard → New Dashboard**.
2. **Size → Automatic** (so it scales on Tableau Public).
3. Layout:

```
┌──────────────────────────────────────────────────────────┐
│              Title: "U.S. Data & AI Job Market"          │
├──────────────────────┬───────────────────────────────────┤
│                      │                                   │
│       MAP            │      TOP COMPANIES BAR            │
│   (Sheet 1)          │      (Sheet 2)                    │
│                      │                                   │
├──────────────────────┴───────────────────────────────────┤
│              POSTINGS TREND (Sheet 3)                    │
├──────────────────────┬───────────────────────────────────┤
│                      │                                   │
│  SALARY BUCKET BAR   │     LISTINGS DETAIL TABLE         │
│   (Sheet 4)          │     (Sheet 5)                     │
│                      │                                   │
└──────────────────────┴───────────────────────────────────┘
```

Drag sheets onto the dashboard to match.

4. **Show parameter control** (right-click parameter → Show Parameter) for
   `Recency (days)` — pin it to the top right.

5. Add interactive filters (right-click each pill → Filters → Show Filter):
   * On the map: **State**.
   * Globally on the dashboard: **Title Family**, **Schedule Type**, **Is Remote**.
   * Set each filter to **"Apply to Worksheets → All Using This Data Source"**
     so they cascade everywhere.

6. **Highlight action** (so clicking a state highlights related rows):
   * Dashboard → **Actions → Add Action → Highlight**.
   * Source: Map sheet.
   * Target: all other sheets.
   * Run on: **Hover**.
   * Field: `state`.

7. **Filter action** (clicking a bar drills into the listings table):
   * Dashboard → **Actions → Add Action → Filter**.
   * Source: Top Companies bar.
   * Target: Listings Detail.
   * Run on: **Select**.
   * Clearing the selection: **Show all values**.

8. Add a small **text object** at the bottom right with your name, dataset
   source ("SerpApi / Google Jobs"), and the date.

---

## 4. Polish pass

* Format → Workbook → choose a clean theme font (e.g. *Tableau Book*).
* Hide grid lines on the map (Format → Lines → None).
* Use a **muted** background color (light gray panel) so visuals pop.
* Set every sheet's tooltip to "Allow selection by category" (default).

---

## 5. Publish to Tableau Public

1. **File → Save to Tableau Public**.
2. Sign in with your student Tableau Public account.
3. Workbook name suggestion: `DSAN-5200 — Data & AI Job Market Dashboard`.
4. After publishing, on the Tableau Public page click **Share** → copy the
   public link.
5. Confirm the dashboard loads in an incognito window (no login).

---

## 6. Submission checklist

* [ ] `HW-5.1/HW-crawl.ipynb` (run if you used the API; otherwise leave the
      utility cells in place).
* [ ] `HW-5.1/HW-clean.ipynb` (run end-to-end so the CSV is reproducible).
* [ ] `HW-5.1/data/clean/jobs.csv` (the dataset that fed Tableau).
* [ ] Public Tableau link (paste in your Canvas submission).
* [ ] One-paragraph note describing the dataset (rows, date range, source).
