# INFO 450 - Cleared for Departure? Flight Delays and Cancellations in Texas

## Team
- Andrea Atoa Ortiz
- Nahom Ghiorghis
- Nathnael Abraham
- Danny Truong

## Project overview
This project analyzes a sample of 60,000 scheduled departures from four Texas airports (DFW, IAH, AUS, and SAT) between August 2025 and July 2026. The data comes from the U.S. Bureau of Transportation Statistics Reporting Carrier On-Time Performance database. The analysis compares airport reliability, delay concentration by route, timing patterns, and airline reliability.

## Repository structure
```text
README.md
requirements.txt
project.ipynb
app.py
data/
  flights_Texas.csv
  flights_clean.csv
  carriers.csv
  airports.csv
src/
  __init__.py
  airport_analysis.py
  data_profile.py
  prepare_data.py
  time_analysis.py
```

## Setup
Use Python 3.10 or newer. From the repository folder, install the packages with:
```bash
pip install -r requirements.txt
```

## Run the notebook
Open `project.ipynb` in Jupyter Notebook or JupyterLab. Run all cells from top to bottom. The notebook reads the files from the relative `data/` folder and saves the cleaned dataset to `data/flights_clean.csv`.

## Run the Streamlit dashboard
From the repository folder, run:
```bash
streamlit run app.py
```
The dashboard includes filters for origin airport, airline, and date range. The charts and summary tables update based on the selected filters.

## Definitions used
- Completed flight: Cancelled = 0 and Diverted = 0.
- On-time arrival: ArrDel15 = 0 among completed flights.
- Cancellation and diversion rates: calculated across all scheduled flights.
- Arrival-delay statistics: use ArrDelay as recorded, including negative values for early arrivals.
- Delay concentration: uses `max(ArrDelay, 0)` so early arrivals contribute zero positive delay minutes.

## Data note
The original regional CSV is retained unchanged. `flights_clean.csv` contains exact duplicates removed, lookup merges, and derived columns used by the analysis and app.
