"""
clean_and_analyze.py

Loads raw_covid_data.csv, cleans it, and computes key trend metrics:
- 7-day rolling average of new cases
- Day-over-day growth rate
- Monthly aggregates per country

Outputs cleaned_covid_data.csv
"""

import pandas as pd
import numpy as np

# ── 1. Load ──────────────────────────────────────────────────────────────────
df = pd.read_csv("raw_covid_data.csv")
print(f"Loaded {len(df)} rows")

# ── 2. Standardize country names ─────────────────────────────────────────────
df["country"] = df["country"].str.strip().str.title()
# Title-case handles "united states" -> "United States", etc.

# ── 3. Parse dates (mixed formats) ───────────────────────────────────────────
df["date"] = pd.to_datetime(df["date"], infer_datetime_format=True, errors="coerce")
bad_dates = df["date"].isna().sum()
if bad_dates:
    print(f"  Dropping {bad_dates} rows with unparseable dates")
    df = df.dropna(subset=["date"])

# ── 4. Remove duplicates ─────────────────────────────────────────────────────
before = len(df)
df = df.drop_duplicates(subset=["date", "country"])
print(f"  Removed {before - len(df)} duplicate rows")

# ── 5. Handle missing numeric values ─────────────────────────────────────────
# Fill missing case/death counts with the country's daily median (robust to outliers)
for col in ["new_cases", "new_deaths"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    country_medians = df.groupby("country")[col].transform("median")
    missing = df[col].isna().sum()
    df[col] = df[col].fillna(country_medians).round().astype(int)
    print(f"  Filled {missing} missing values in '{col}' with country median")

# ── 6. Sort ───────────────────────────────────────────────────────────────────
df = df.sort_values(["country", "date"]).reset_index(drop=True)

# ── 7. Compute 7-day rolling average ─────────────────────────────────────────
df["cases_7day_avg"] = (
    df.groupby("country")["new_cases"]
    .transform(lambda x: x.rolling(7, min_periods=1).mean().round(1))
)

# ── 8. Compute day-over-day growth rate (%) ───────────────────────────────────
df["cases_growth_pct"] = (
    df.groupby("country")["new_cases"]
    .transform(lambda x: x.pct_change() * 100)
).round(2)

# ── 9. Add month column for aggregation ──────────────────────────────────────
df["month"] = df["date"].dt.to_period("M").astype(str)

# ── 10. Monthly summary ───────────────────────────────────────────────────────
monthly = (
    df.groupby(["country", "month"])
    .agg(total_cases=("new_cases", "sum"),
         total_deaths=("new_deaths", "sum"),
         avg_daily_cases=("new_cases", "mean"))
    .round(1)
    .reset_index()
)

print("\nMonthly totals (sample):")
print(monthly[monthly["country"] == "United States"].to_string(index=False))

# ── 11. Save ──────────────────────────────────────────────────────────────────
df.to_csv("cleaned_covid_data.csv", index=False)
monthly.to_csv("monthly_summary.csv", index=False)
print(f"\nCleaned dataset saved: {len(df)} rows → cleaned_covid_data.csv")
print("Monthly summary saved → monthly_summary.csv")