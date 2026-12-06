# COVID-19 Data Cleaning + Insights

A beginner-to-intermediate Python/Pandas project that takes a realistic messy COVID-19 dataset, cleans it, computes key trend metrics, and produces clear visualizations.

## Skills Demonstrated
- Python & Pandas (data cleaning, transformation, aggregation)
- Handling missing values, duplicates, and inconsistent formats
- Computing rolling averages and growth rates
- Data visualization with Matplotlib

## Project Structure

```
covid-insights/
├── README.md
├── generate_raw_data.py   # Generates a realistic messy CSV dataset
├── clean_and_analyze.py   # Cleans data and computes trend metrics
├── visualize.py           # Produces charts from the cleaned data
└── findings.md            # Written summary of insights
```

## Setup

**Requirements:** Python 3.8+

Install dependencies:
```bash
pip install pandas matplotlib
```

## How to Run

Run the scripts in order:

```bash
# Step 1: Generate the raw messy dataset
python generate_raw_data.py

# Step 2: Clean the data and compute metrics
python clean_and_analyze.py

# Step 3: Produce visualizations
python visualize.py
```

This will create:
- `raw_covid_data.csv` — the messy input data
- `cleaned_covid_data.csv` — the cleaned, processed dataset
- `charts/` — a folder containing PNG chart files

## Key Findings

See [findings.md](findings.md) for a written summary of the insights uncovered during analysis.

## Data Note

The dataset is synthetically generated to simulate a real messy COVID-19 case report file. It intentionally includes missing values, duplicate rows, inconsistent date formats, and mixed-case country names — common issues in real public health data.