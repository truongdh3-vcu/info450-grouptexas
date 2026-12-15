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

## Running the Dashboard

The project dashboard is hosted through Streamlit Community Cloud.

To access the dashboard, visit the deployed Streamlit application:

https://info450-grouptexas-hn3okmf9me7xbmhkapjkdc.streamlit.app/

The dashboard allows users to explore flight delays and cancellations across four major Texas airports: DFW, IAH, AUS, and SAT.

## Project Files

- `app.py`: Streamlit dashboard application.
- `project.ipynb`: Data cleaning, exploration, statistical analysis, and project evaluation.
- `data/`: Original and cleaned flight datasets and lookup files.
- `src/`: Supporting Python analysis modules.
- `requirements.txt`: Required Python libraries.
- `final_presentation.pdf`: Final project presentation.
