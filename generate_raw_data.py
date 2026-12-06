"""
generate_raw_data.py

Generates a realistic, intentionally messy COVID-19 CSV dataset
for use in the cleaning and analysis pipeline.
"""

import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

COUNTRIES = ["United States", "united states", "India", "INDIA", "Brazil",
             "brazil", "Germany", "germany", "United Kingdom", "united kingdom"]

COUNTRY_MAP = {
    "united states": "United States",
    "india": "India",
    "brazil": "Brazil",
    "germany": "Germany",
    "united kingdom": "United Kingdom",
}

date_range = pd.date_range(start="2021-01-01", end="2021-06-30", freq="D")

rows = []
for date in date_range:
    for country in set(c.lower() for c in COUNTRIES):
        # Simulate realistic daily case counts with some growth then decline
        base = {"united states": 150000, "india": 20000, "brazil": 60000,
                "germany": 15000, "united kingdom": 50000}[country]
        day_index = (date - pd.Timestamp("2021-01-01")).days
        noise = np.random.normal(0, base * 0.1)
        wave = np.sin(day_index / 30) * base * 0.4
        new_cases = max(0, int(base + wave + noise))
        new_deaths = max(0, int(new_cases * np.random.uniform(0.01, 0.025)))

        # Random country name casing inconsistency
        display_country = random.choice([c for c in COUNTRIES
                                         if c.lower() == country])

        # Introduce missing values (~8% of rows)
        if random.random() < 0.08:
            new_cases = np.nan
        if random.random() < 0.08:
            new_deaths = np.nan

        # Introduce date format inconsistency
        if random.random() < 0.3:
            date_str = date.strftime("%m/%d/%Y")
        elif random.random() < 0.3:
            date_str = date.strftime("%d-%m-%Y")
        else:
            date_str = date.strftime("%Y-%m-%d")

        rows.append({
            "date": date_str,
            "country": display_country,
            "new_cases": new_cases,
            "new_deaths": new_deaths,
        })

df = pd.DataFrame(rows)

# Inject ~5% duplicate rows
num_dupes = int(len(df) * 0.05)
dupe_indices = np.random.choice(df.index, size=num_dupes, replace=False)
dupes = df.loc[dupe_indices]
df = pd.concat([df, dupes], ignore_index=True)

# Shuffle
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

df.to_csv("raw_covid_data.csv", index=False)
print(f"Raw dataset saved: {len(df)} rows (including duplicates and missing values)")