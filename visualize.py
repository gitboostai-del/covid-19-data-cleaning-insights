"""
visualize.py

Reads cleaned_covid_data.csv and monthly_summary.csv,
then produces three charts saved to the charts/ directory.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("cleaned_covid_data.csv", parse_dates=["date"])
monthly = pd.read_csv("monthly_summary.csv")

COUNTRIES = ["United States", "India", "Brazil", "Germany", "United Kingdom"]
COLORS = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]

# ── Chart 1: 7-day rolling average of new cases ──────────────────────────────
fig, ax = plt.subplots(figsize=(12, 6))

for country, color in zip(COUNTRIES, COLORS):
    subset = df[df["country"] == country]
    ax.plot(subset["date"], subset["cases_7day_avg"],
            label=country, color=color, linewidth=2)

ax.set_title("COVID-19: 7-Day Rolling Average of New Cases (Jan–Jun 2021)",
             fontsize=14, fontweight="bold")
ax.set_xlabel("Date")
ax.set_ylabel("New Cases (7-day avg)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
ax.legend(loc="upper right")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("charts/rolling_avg_cases.png", dpi=150)
plt.close()
print("Saved: charts/rolling_avg_cases.png")

# ── Chart 2: Total monthly cases per country (grouped bar) ───────────────────
pivot = monthly.pivot(index="month", columns="country", values="total_cases")[COUNTRIES]

fig, ax = plt.subplots(figsize=(12, 6))
pivot.plot(kind="bar", ax=ax, color=COLORS, edgecolor="white", width=0.75)

ax.set_title("Total Monthly COVID-19 Cases by Country (2021)",
             fontsize=14, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Total New Cases")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
ax.legend(title="Country", bbox_to_anchor=(1.01, 1), loc="upper left")
ax.set_xticklabels(pivot.index, rotation=30, ha="right")
ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("charts/monthly_cases_bar.png", dpi=150)
plt.close()
print("Saved: charts/monthly_cases_bar.png")

# ── Chart 3: Case fatality rate (deaths / cases) over time ───────────────────
fig, ax = plt.subplots(figsize=(12, 6))

for country, color in zip(COUNTRIES, COLORS):
    subset = df[df["country"] == country].copy()
    subset["cfr"] = (subset["new_deaths"] / subset["new_cases"].replace(0, pd.NA)) * 100
    cfr_smooth = subset["cfr"].rolling(7, min_periods=1).mean()
    ax.plot(subset["date"], cfr_smooth, label=country, color=color, linewidth=2)

ax.set_title("COVID-19: 7-Day Smoothed Case Fatality Rate (Jan–Jun 2021)",
             fontsize=14, fontweight="bold")
ax.set_xlabel("Date")
ax.set_ylabel("Case Fatality Rate (%)")
ax.legend(loc="upper right")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("charts/case_fatality_rate.png", dpi=150)
plt.close()
print("Saved: charts/case_fatality_rate.png")

print("\nAll charts saved to charts/")