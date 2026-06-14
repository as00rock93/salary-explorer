#!/usr/bin/env python3
"""
Salary dataset builder — the DATA MOAT.

This stub generates a realistic mock dataset using only the stdlib so the Astro
build runs out of the box. Replace the `generate_mock_rows()` body with your real
pipeline (Polars / PySpark ingest -> normalize -> dedupe -> percentiles).

Contract (do not change the output schema — Astro depends on it):
    src/data/salaries.json : list of objects with keys
        role, city, exp, p25, p50, p75, p90, n, currency, updated

Quality rule enforced downstream in Astro: rows with n < MIN_SAMPLE are dropped
so no thin pages get published. We still emit them here so the sweep can see them.
"""

import json
import random
from datetime import date
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "src" / "data" / "salaries.json"
MIN_SAMPLE = 5  # informational only here; Astro enforces the gate

# In the real pipeline these come from your normalized taxonomy tables.
ROLES = [
    ("data-engineer", "Data Engineer", 1.00),
    ("senior-data-engineer", "Senior Data Engineer", 1.45),
    ("data-analyst", "Data Analyst", 0.70),
    ("analytics-engineer", "Analytics Engineer", 0.95),
    ("ml-engineer", "Machine Learning Engineer", 1.30),
]
CITIES = [
    ("bangalore", "Bangalore", 1.15),
    ("pune", "Pune", 1.00),
    ("hyderabad", "Hyderabad", 1.05),
    ("mumbai", "Mumbai", 1.20),
    ("delhi-ncr", "Delhi NCR", 1.10),
    ("chennai", "Chennai", 0.98),
    ("remote-india", "Remote (India)", 1.08),
]
EXP_BANDS = [
    ("0-2", 0.65),
    ("3-5", 1.00),
    ("6-10", 1.55),
    ("10-plus", 2.10),
]

# Base median for Data Engineer, Pune, 3-5 yrs, in INR/year.
BASE_MEDIAN = 1_800_000


def generate_mock_rows():
    rng = random.Random(42)  # deterministic builds
    rows = []
    for role_slug, role_name, role_mult in ROLES:
        for city_slug, city_name, city_mult in CITIES:
            for exp_slug, exp_mult in EXP_BANDS:
                median = BASE_MEDIAN * role_mult * city_mult * exp_mult
                spread = median * 0.30
                p50 = round(median, -3)
                p25 = round(median - spread * 0.8, -3)
                p75 = round(median + spread * 0.9, -3)
                p90 = round(median + spread * 1.6, -3)
                n = rng.randint(2, 80)  # some intentionally < MIN_SAMPLE
                rows.append({
                    "role": role_slug,
                    "role_name": role_name,
                    "city": city_slug,
                    "city_name": city_name,
                    "exp": exp_slug,
                    "p25": int(p25),
                    "p50": int(p50),
                    "p75": int(p75),
                    "p90": int(p90),
                    "n": n,
                    "currency": "INR",
                    "updated": date.today().isoformat(),
                })
    return rows


def main():
    rows = generate_mock_rows()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    publishable = sum(1 for r in rows if r["n"] >= MIN_SAMPLE)
    print(f"[etl] wrote {len(rows)} rows -> {OUT}")
    print(f"[etl] {publishable} publishable (n>={MIN_SAMPLE}), "
          f"{len(rows) - publishable} below sample gate")


if __name__ == "__main__":
    main()
