
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Texas Flight Analysis",
    page_icon="✈️",
    layout="wide"
)

# Load data
data_path = Path(__file__).parent / "data" / "flights_clean.csv"

if not data_path.exists():
    st.error("Could not find data/flights_clean.csv. Make sure the data folder is in your GitHub repository.")
    st.stop()

df = pd.read_csv(data_path)

# Prepare columns
df["FlightDate"] = pd.to_datetime(df["FlightDate"], errors="coerce")

for column in ["Cancelled", "Diverted", "ArrDel15", "ArrDelay", "DepHour"]:
    if column in df.columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

df["Cancelled"] = df["Cancelled"].fillna(0)
df["Diverted"] = df["Diverted"].fillna(0)

# Identify completed flights
df["Completed"] = (df["Cancelled"] == 0) & (df["Diverted"] == 0)

# Dashboard title
st.title("Texas Flight Delays and Cancellations")
st.write(
    "Explore flight delays, cancellations, and airline performance "
    "at four major Texas airports."
)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

if "Origin" in df.columns:
    airports = sorted(df["Origin"].dropna().unique())
    selected_airports = st.sidebar.multiselect(
        "Select Airports",
        airports,
        default=airports
    )
else:
    selected_airports = []

if "AirlineName" in df.columns:
    airlines = sorted(df["AirlineName"].dropna().unique())
    selected_airlines = st.sidebar.multiselect(
        "Select Airlines",
        airlines,
        default=airlines
    )
else:
    selected_airlines = []

if df["FlightDate"].notna().any():
    min_date = df["FlightDate"].min().date()
    max_date = df["FlightDate"].max().date()

    selected_dates = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
else:
    selected_dates = None

# Apply filters
filtered = df.copy()

if "Origin" in filtered.columns:
    filtered = filtered[filtered["Origin"].isin(selected_airports)]

if "AirlineName" in filtered.columns:
    filtered = filtered[filtered["AirlineName"].isin(selected_airlines)]

if selected_dates and len(selected_dates) == 2:
    start_date, end_date = selected_dates
    filtered = filtered[
        (filtered["FlightDate"].dt.date >= start_date) &
        (filtered["FlightDate"].dt.date <= end_date)
    ]

# Completed flights exclude cancellations and diversions
completed = filtered[filtered["Completed"]].copy()

if filtered.empty:
    st.warning("No flights match the selected filters.")
    st.stop()

# Key metrics
total_flights = len(filtered)
cancelled_flights = int(filtered["Cancelled"].sum())
diverted_flights = int(filtered["Diverted"].sum())
completed_count = len(completed)

cancellation_rate = cancelled_flights / total_flights * 100

if len(completed) > 0 and "ArrDel15" in completed.columns:
    on_time_rate = (completed["ArrDel15"] == 0).mean() * 100
else:
    on_time_rate = 0

st.subheader("Flight Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Scheduled Flights", f"{total_flights:,}")
col2.metric("Completed Flights", f"{completed_count:,}")
col3.metric("Cancelled Flights", f"{cancelled_flights:,}")
col4.metric("Cancellation Rate", f"{cancellation_rate:.2f}%")
col5.metric("On-Time Arrival Rate", f"{on_time_rate:.2f}%")

st.divider()

# Charts
st.subheader("Flight Performance Trends")

left, right = st.columns(2)

with left:
    if len(completed) and "ArrDel15" in completed.columns:
        monthly = completed.dropna(subset=["FlightDate"]).copy()

        monthly["Month"] = monthly["FlightDate"].dt.to_period("M").astype(str)

        monthly = monthly.groupby("Month")["ArrDel15"].apply(
            lambda x: (x == 0).mean() * 100
        ).reset_index(name="On_Time_Rate")

        fig = px.line(
            monthly,
            x="Month",
            y="On_Time_Rate",
            markers=True,
            title="Monthly On-Time Arrival Percentage"
        )

        fig.update_layout(
            xaxis_title="Month",
            yaxis_title="On-time arrivals (%)",
            yaxis_range=[0, 100]
        )

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No completed flights are available for the monthly chart.")

with right:
    if len(completed) and {"DepHour", "ArrDelay"}.issubset(completed.columns):
        by_hour = completed.groupby("DepHour", as_index=False)["ArrDelay"].mean()

        fig = px.bar(
            by_hour,
            x="DepHour",
            y="ArrDelay",
            title="Average Arrival Delay by Scheduled Departure Hour"
        )

        fig.update_layout(
            xaxis_title="Scheduled departure hour",
            yaxis_title="Average arrival delay (minutes)"
        )

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Hourly delay data is unavailable.")

st.divider()

# Airport reliability summary
st.subheader("Airport Reliability Summary")

if "Origin" in filtered.columns:
    airport_summary = filtered.groupby("Origin").agg(
        Scheduled_Flights=("Origin", "size"),
        Cancelled_Flights=("Cancelled", "sum"),
        Diverted_Flights=("Diverted", "sum")
    )

    airport_summary["Cancellation_Rate_%"] = (
        airport_summary["Cancelled_Flights"] /
        airport_summary["Scheduled_Flights"] * 100
    )

    if len(completed):
        completed_by_airport = completed.groupby("Origin").agg(
            Completed_Flights=("Origin", "size"),
            On_Time_Rate=("ArrDel15", lambda x: (x == 0).mean() * 100),
            Average_Arrival_Delay=("ArrDelay", "mean")
        )

        airport_summary = airport_summary.join(completed_by_airport)

    st.dataframe(
        airport_summary.round(2),
        use_container_width=True
    )
else:
    st.info("Airport information is unavailable.")

st.divider()

# Airline performance
st.subheader("Airline Performance")

if len(completed) and "AirlineName" in completed.columns:
    group_columns = ["AirlineName"]

    if "CarrierType" in completed.columns:
        group_columns.append("CarrierType")

    airline_summary = completed.groupby(group_columns).agg(
        Completed_Flights=("AirlineName", "size"),
        On_Time_Rate=("ArrDel15", lambda x: (x == 0).mean() * 100),
        Average_Arrival_Delay=("ArrDelay", "mean")
    ).reset_index()

    airline_summary = airline_summary.sort_values(
        "On_Time_Rate",
        ascending=False
    )

    st.dataframe(
        airline_summary.round(2),
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No completed flights are available for airline performance.")

# Definitions
st.divider()

st.caption(
    "Definitions: On-time arrivals are flights arriving less than 15 minutes "
    "after their scheduled arrival time. Cancelled and diverted flights are "
    "excluded from arrival-delay calculations and reported separately."
)
