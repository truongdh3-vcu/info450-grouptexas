import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Texas Flight Analysis",
    layout="wide"
)

left, right = st.columns(2)
with left:
    if len(completed):
        monthly = completed.groupby(completed["FlightDate"].dt.to_period("M"))["ArrDel15"].apply(lambda x: (x == 0).mean() * 100).reset_index()
        monthly["Month"] = monthly["FlightDate"].astype(str)
        fig = px.line(monthly, x="Month", y="ArrDel15", markers=True, title="Monthly On-Time Arrival Percentage")
        fig.update_layout(xaxis_title="Month", yaxis_title="On-time arrivals (%)", yaxis_range=[0, 100])
        st.plotly_chart(fig, width="stretch")
    else:
        st.info("No completed flights are available for the monthly chart.")
with right:
    if len(completed):
        by_hour = completed.groupby("DepHour", as_index=False)["ArrDelay"].mean()
        fig = px.bar(by_hour, x="DepHour", y="ArrDelay", title="Average Arrival Delay by Scheduled Departure Hour")
        fig.update_layout(xaxis_title="Scheduled departure hour", yaxis_title="Average arrival delay (minutes)")
        st.plotly_chart(fig, width="stretch")
    else:
        st.info("No completed flights are available for the hourly chart.")

st.subheader("Airport reliability summary")
if len(filtered):
    airport_summary = filtered.groupby("Origin").agg(
        Scheduled_Flights=("Origin", "size"),
        Cancelled_Flights=("Cancelled", "sum"),
        Diverted_Flights=("Diverted", "sum")
    )
    airport_summary["Cancellation_Rate_%"] = airport_summary["Cancelled_Flights"] / airport_summary["Scheduled_Flights"] * 100
    completed_by_airport = completed.groupby("Origin").agg(
        Completed_Flights=("ArrDelay", "count"),
        On_Time_Rate=("ArrDel15", lambda x: (x == 0).mean() * 100),
        Average_Arrival_Delay=("ArrDelay", "mean")
    )
    airport_summary = airport_summary.join(completed_by_airport).reset_index()
    st.dataframe(airport_summary.round(2), width="stretch", hide_index=True)

st.subheader("Airline performance")
if len(completed):
    airline_summary = completed.groupby(["AirlineName", "CarrierType"]).agg(
        Completed_Flights=("ArrDelay", "count"),
        On_Time_Rate=("ArrDel15", lambda x: (x == 0).mean() * 100),
        Average_Arrival_Delay=("ArrDelay", "mean")
    ).reset_index().sort_values("On_Time_Rate", ascending=False)
    st.dataframe(airline_summary.round(2), width="stretch", hide_index=True)
else:
    st.info("No completed flights are available for airline performance.")

st.caption("Definitions: on-time means arrival less than 15 minutes after schedule. Cancelled and diverted flights are excluded from arrival-delay calculations and reported separately.")
