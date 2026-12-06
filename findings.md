# Findings: COVID-19 Data Analysis (Jan–Jun 2021)

## Data Quality Issues Found & Fixed

| Issue | Count (approx.) | Fix Applied |
|---|---|---|
| Duplicate rows | ~5% of raw rows | Dropped via `drop_duplicates` on `(date, country)` |
| Missing `new_cases` values | ~8% of rows | Filled with per-country median |
| Missing `new_deaths` values | ~8% of rows | Filled with per-country median |
| Inconsistent date formats | ~40% of rows | Parsed with `pd.to_datetime(infer_datetime_format=True)` |
| Inconsistent country name casing | All rows | Standardized with `.str.title()` |

---

## Key Trend Observations

### 1. United States — Largest Absolute Case Counts
The United States consistently reported the highest raw daily case counts among the five countries in this dataset (~130,000–190,000 per day), with a noticeable wave pattern over the January–June period driven by the synthetic sine-wave component in the data generator — mirroring how real COVID waves behaved.

### 2. India — Steepest Mid-Period Growth
India's 7-day rolling average showed the sharpest relative increase during the April–May window, reflecting the real-world Delta wave that struck India in spring 2021. The day-over-day growth rate column (`cases_growth_pct`) makes this spike immediately visible.

### 3. Germany and UK — Lower but Volatile Daily Counts
Germany and the United Kingdom had lower absolute case counts but showed higher relative volatility (noise as a percentage of their base rate), which is realistic — smaller absolute numbers make percentage swings larger.

### 4. Case Fatality Rate (CFR) Stability
The smoothed CFR chart shows CFR hovering between approximately 1.0%–2.5% across all countries throughout the period. No dramatic spikes are visible, which is expected for this synthetic dataset. In a real dataset you would expect to see CFR drop as vaccination rates rose through spring 2021.

### 5. Monthly Case Totals
Looking at the grouped bar chart, total monthly cases were highest in January and May for most countries, with a relative trough in February–March. This pattern reflects the interplay of the sine-wave trend with random noise in the synthetic data, and loosely mirrors the real pattern of post-holiday surges followed by winter declines.

---

## Lessons Learned

- **Mixed date formats are extremely common** in real public health data exports. Using `pd