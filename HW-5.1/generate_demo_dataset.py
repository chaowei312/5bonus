"""Generate a realistic demo dataset that mimics what HW-clean.ipynb would output.

Use this if you want to build/test the Tableau dashboard immediately without
spending SerpApi calls. Once you run the real scraper + cleaner, replace
`data/clean/jobs.csv` with the real one and Tableau will pick up the new data.

Run:

    python generate_demo_dataset.py
"""
from __future__ import annotations

import csv
import os
import random
from datetime import datetime, timedelta

random.seed(20260429)

OUT_DIR  = "data/clean"
OUT_PATH = os.path.join(OUT_DIR, "jobs.csv")
os.makedirs(OUT_DIR, exist_ok=True)

JOB_TITLES = [
    "Data Scientist",
    "Senior Data Scientist",
    "Machine Learning Engineer",
    "Senior Machine Learning Engineer",
    "Artificial Intelligence Specialist",
    "Data Analyst",
    "Senior Data Analyst",
    "Business Intelligence Analyst",
    "Research Scientist (AI/ML)",
    "Deep Learning Engineer",
    "NLP Engineer",
    "Computer Vision Engineer",
    "Data Engineer",
    "Senior Data Engineer",
    "Applied Scientist",
    "Quantitative Analyst",
    "AI Solutions Architect",
    "Statistician",
    "Big Data Engineer",
    "Data Science Consultant",
    "Automation Engineer",
    "Analytics Manager",
    "Operations Research Analyst",
    "Robotics Engineer",
    "Bioinformatics Data Scientist",
    "Financial Data Scientist",
    "Customer Insights Analyst",
    "Marketing Data Analyst",
    "Data Strategy Manager",
    "Cloud AI Engineer",
    "Computational Scientist",
    "Fraud Detection Specialist",
    "Risk Analyst",
    "Data Architect",
]

SEARCH_KEYWORDS = [
    "Data Scientist", "Machine Learning Engineer", "Artificial Intelligence Specialist",
    "Data Analyst", "Business Intelligence Analyst", "Research Scientist (AI-ML)",
    "Deep Learning Engineer", "NLP Engineer", "Computer Vision Engineer",
    "Data Engineer", "Applied Scientist", "Quantitative Analyst",
    "AI Solutions Architect", "Statistician", "Big Data Engineer",
    "Data Science Consultant", "Automation Engineer", "Analytics Manager",
    "Operations Research Analyst", "Robotics Engineer", "Bioinformatics Data Scientist",
    "Financial Data Scientist", "Customer Insights Analyst", "Marketing Data Analyst",
    "Data Strategy Manager", "Cloud AI Engineer", "Computational Scientist",
    "Fraud Detection Specialist", "Risk Analyst", "Data Architect",
]

COMPANIES = [
    "Capital One", "JP Morgan Chase", "Goldman Sachs", "Bank of America", "Wells Fargo",
    "Google", "Meta", "Amazon", "Microsoft", "Apple", "Netflix", "Uber", "Airbnb",
    "Lyft", "DoorDash", "Stripe", "Square", "Snowflake", "Databricks", "Palantir",
    "Pfizer", "Moderna", "Johnson & Johnson", "Merck", "Genentech", "Eli Lilly",
    "Boeing", "Lockheed Martin", "Raytheon", "Northrop Grumman", "BAE Systems",
    "Tesla", "Ford", "General Motors", "Rivian", "Toyota Research Institute",
    "Visa", "Mastercard", "PayPal", "American Express",
    "IBM", "Oracle", "Salesforce", "ServiceNow", "Workday", "Adobe", "Intuit",
    "Walmart Labs", "Target", "Home Depot", "Costco Tech",
    "McKinsey", "BCG", "Deloitte", "PwC", "Accenture", "EY", "KPMG",
    "Pinterest", "Reddit", "TikTok", "LinkedIn",
    "Cruise", "Waymo", "NVIDIA", "AMD", "Intel", "Qualcomm",
    "Anthropic", "OpenAI", "Hugging Face", "Cohere", "Mistral",
    "Two Sigma", "Citadel", "Jane Street", "Hudson River Trading",
    "Mayo Clinic", "Cleveland Clinic", "Kaiser Permanente",
    "Spotify", "Roblox", "EA", "Activision",
    "Walmart", "CVS Health", "UnitedHealth Group", "Humana", "Anthem",
]

LOCATIONS = [
    ("New York", "NY", 40.7128, -74.0060),
    ("San Francisco", "CA", 37.7749, -122.4194),
    ("Mountain View", "CA", 37.3861, -122.0839),
    ("San Jose", "CA", 37.3382, -121.8863),
    ("Seattle", "WA", 47.6062, -122.3321),
    ("Redmond", "WA", 47.6740, -122.1215),
    ("Boston", "MA", 42.3601, -71.0589),
    ("Cambridge", "MA", 42.3736, -71.1097),
    ("Austin", "TX", 30.2672, -97.7431),
    ("Dallas", "TX", 32.7767, -96.7970),
    ("Houston", "TX", 29.7604, -95.3698),
    ("Chicago", "IL", 41.8781, -87.6298),
    ("Washington", "DC", 38.9072, -77.0369),
    ("Arlington", "VA", 38.8816, -77.0910),
    ("McLean", "VA", 38.9339, -77.1773),
    ("Atlanta", "GA", 33.7490, -84.3880),
    ("Denver", "CO", 39.7392, -104.9903),
    ("Boulder", "CO", 40.0150, -105.2705),
    ("Los Angeles", "CA", 34.0522, -118.2437),
    ("San Diego", "CA", 32.7157, -117.1611),
    ("Phoenix", "AZ", 33.4484, -112.0740),
    ("Portland", "OR", 45.5152, -122.6784),
    ("Minneapolis", "MN", 44.9778, -93.2650),
    ("Pittsburgh", "PA", 40.4406, -79.9959),
    ("Philadelphia", "PA", 39.9526, -75.1652),
    ("Charlotte", "NC", 35.2271, -80.8431),
    ("Raleigh", "NC", 35.7796, -78.6382),
    ("Miami", "FL", 25.7617, -80.1918),
    ("Tampa", "FL", 27.9506, -82.4572),
    ("Detroit", "MI", 42.3314, -83.0458),
    ("Ann Arbor", "MI", 42.2808, -83.7430),
    ("Salt Lake City", "UT", 40.7608, -111.8910),
    ("Nashville", "TN", 36.1627, -86.7816),
    ("Indianapolis", "IN", 39.7684, -86.1581),
    ("Columbus", "OH", 39.9612, -82.9988),
    ("St. Louis", "MO", 38.6270, -90.1994),
    ("Kansas City", "MO", 39.0997, -94.5786),
    ("Las Vegas", "NV", 36.1699, -115.1398),
    ("Newark", "NJ", 40.7357, -74.1724),
    ("Princeton", "NJ", 40.3573, -74.6672),
    ("Anywhere", None, None, None),  # remote
]

SCHEDULE_TYPES = ["Full-time", "Full-time", "Full-time", "Full-time", "Contractor", "Internship"]
VIA_BOARDS     = ["LinkedIn", "Indeed", "Glassdoor", "ZipRecruiter", "Built In", "Greenhouse",
                  "Lever", "Workday", "company website", "SimplyHired"]

US_STATES = {
    "AL":"Alabama","AK":"Alaska","AZ":"Arizona","AR":"Arkansas","CA":"California",
    "CO":"Colorado","CT":"Connecticut","DE":"Delaware","FL":"Florida","GA":"Georgia",
    "HI":"Hawaii","ID":"Idaho","IL":"Illinois","IN":"Indiana","IA":"Iowa",
    "KS":"Kansas","KY":"Kentucky","LA":"Louisiana","ME":"Maine","MD":"Maryland",
    "MA":"Massachusetts","MI":"Michigan","MN":"Minnesota","MS":"Mississippi",
    "MO":"Missouri","MT":"Montana","NE":"Nebraska","NV":"Nevada","NH":"New Hampshire",
    "NJ":"New Jersey","NM":"New Mexico","NY":"New York","NC":"North Carolina",
    "ND":"North Dakota","OH":"Ohio","OK":"Oklahoma","OR":"Oregon","PA":"Pennsylvania",
    "RI":"Rhode Island","SC":"South Carolina","SD":"South Dakota","TN":"Tennessee",
    "TX":"Texas","UT":"Utah","VT":"Vermont","VA":"Virginia","WA":"Washington",
    "WV":"West Virginia","WI":"Wisconsin","WY":"Wyoming","DC":"District of Columbia",
}

# Heuristic salary bands per role (annual USD, mid-point), expanded with seniority modifier
ROLE_BANDS = {
    "Data Scientist":               (110_000, 165_000),
    "Senior Data Scientist":        (160_000, 230_000),
    "Machine Learning Engineer":    (140_000, 210_000),
    "Senior Machine Learning Engineer": (185_000, 290_000),
    "Artificial Intelligence Specialist": (130_000, 200_000),
    "Data Analyst":                 (70_000, 110_000),
    "Senior Data Analyst":          (95_000,  140_000),
    "Business Intelligence Analyst":(80_000, 120_000),
    "Research Scientist (AI/ML)":   (170_000, 280_000),
    "Deep Learning Engineer":       (160_000, 240_000),
    "NLP Engineer":                 (150_000, 225_000),
    "Computer Vision Engineer":     (155_000, 230_000),
    "Data Engineer":                (115_000, 175_000),
    "Senior Data Engineer":         (160_000, 240_000),
    "Applied Scientist":            (170_000, 260_000),
    "Quantitative Analyst":         (130_000, 220_000),
    "AI Solutions Architect":       (155_000, 230_000),
    "Statistician":                 (95_000,  150_000),
    "Big Data Engineer":            (130_000, 200_000),
    "Data Science Consultant":      (110_000, 180_000),
    "Automation Engineer":          (90_000,  140_000),
    "Analytics Manager":            (135_000, 210_000),
    "Operations Research Analyst":  (95_000,  150_000),
    "Robotics Engineer":            (130_000, 210_000),
    "Bioinformatics Data Scientist":(110_000, 170_000),
    "Financial Data Scientist":     (140_000, 220_000),
    "Customer Insights Analyst":    (80_000,  125_000),
    "Marketing Data Analyst":       (75_000,  115_000),
    "Data Strategy Manager":        (140_000, 210_000),
    "Cloud AI Engineer":            (140_000, 220_000),
    "Computational Scientist":      (115_000, 180_000),
    "Fraud Detection Specialist":   (105_000, 160_000),
    "Risk Analyst":                 (90_000,  140_000),
    "Data Architect":               (140_000, 220_000),
}

# Hub-city multiplier (real cost-of-living-ish bump)
HUB_MULT = {
    "CA": 1.18, "NY": 1.15, "WA": 1.12, "MA": 1.10, "DC": 1.08, "VA": 1.06,
    "CO": 1.03, "IL": 1.02, "TX": 1.00,
}

DESCRIPTIONS = [
    "We are looking for a passionate {title} to join our growing team. You will work cross-functionally to deliver impactful, data-driven products at scale. Strong Python, SQL, and ML fundamentals required.",
    "Join {company} as a {title}. You will design experiments, build models, and partner with engineering to ship production analytics. Experience with cloud platforms (AWS/GCP/Azure) preferred.",
    "{company} is hiring a {title} to drive measurable business outcomes through advanced analytics, modeling, and storytelling. Comfort with Python, SQL, and modern ML frameworks expected.",
    "As a {title} you will own the full data lifecycle: ingestion, modeling, evaluation, and deployment. We value clear writing, scientific rigor, and shipping in iterations.",
    "We need a {title} to help us scale our data platform. You'll partner closely with product and engineering to land high-leverage features and influence roadmap.",
]

def pick_title():
    return random.choice(JOB_TITLES)

def pick_location():
    return random.choice(LOCATIONS)

def make_salary(title, state):
    low, high = ROLE_BANDS.get(title, (80_000, 140_000))
    mult = HUB_MULT.get(state, 1.0)
    low  = int(low  * mult * random.uniform(0.93, 1.05))
    high = int(high * mult * random.uniform(1.00, 1.12))
    high = max(high, low + 10_000)
    # round to nearest 1000
    low  = (low  // 1000) * 1000
    high = (high // 1000) * 1000
    if random.random() < 0.6:
        # express as a string range w/ K (the most common SerpApi format)
        salary_text = f"${low // 1000}K\u2013${high // 1000}K a year"
    elif random.random() < 0.5:
        salary_text = f"${low:,}\u2013${high:,} a year"
    else:
        # hourly form (~2080 hrs/yr)
        salary_text = f"${round(low/2080):.2f}\u2013${round(high/2080):.2f} an hour"
    return low, high, (low + high) // 2, salary_text

def make_posted(now):
    n = random.choice([0, 0, 1, 1, 2, 3, 4, 5, 7, 10, 14, 21, 30, 45, 60])
    if n == 0:
        return "Just posted", 0, now
    if n < 7:
        return f"{n} day{'s' if n != 1 else ''} ago", n, now - timedelta(days=n)
    if n < 30:
        wk = n // 7
        return f"{wk} week{'s' if wk != 1 else ''} ago", n, now - timedelta(days=n)
    mo = max(1, n // 30)
    return f"{mo} month{'s' if mo != 1 else ''} ago", n, now - timedelta(days=n)

def main(n_rows: int = 650):
    now = datetime(2026, 4, 29, 12, 0, 0)
    rows = []
    for _ in range(n_rows):
        title   = pick_title()
        company = random.choice(COMPANIES)
        city, state, _lat, _lng = pick_location()
        is_remote = (city == "Anywhere")
        if is_remote:
            location = "Anywhere"
            state_name = None
        else:
            location = f"{city}, {state}"
            state_name = US_STATES.get(state)
        wfh = is_remote or (random.random() < 0.18)

        # salary present ~70% of the time
        if random.random() < 0.70:
            low, high, mid, salary_text = make_salary(title, state if state else "CA")
        else:
            low = high = mid = None
            salary_text = None

        posted_text, age_days, posted_date = make_posted(now)
        keyword = random.choice(SEARCH_KEYWORDS)

        rows.append({
            "search_keyword":  keyword,
            "title":           title,
            "company":         company,
            "location":        location,
            "city":            (None if is_remote else city),
            "state":           state,
            "state_name":      state_name,
            "is_remote":       is_remote,
            "work_from_home":  wfh,
            "via":             f"via {random.choice(VIA_BOARDS)}",
            "schedule_type":   random.choice(SCHEDULE_TYPES),
            "posted_at_text":  posted_text,
            "posted_age_days": age_days,
            "posted_date":     posted_date.strftime("%Y-%m-%d"),
            "salary_text":     salary_text,
            "salary_low":      low,
            "salary_high":     high,
            "salary_mid":      mid,
            "description":     random.choice(DESCRIPTIONS).format(title=title, company=company),
            "job_id":          f"demo-{random.randint(10**11, 10**12 - 1)}",
            "collected_at":    now.strftime("%Y%m%d_%H%M%S"),
            "source_file":     "demo_dataset.json",
        })

    fieldnames = list(rows[0].keys())
    with open(OUT_PATH, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {OUT_PATH} with {len(rows)} rows")


if __name__ == "__main__":
    main()
