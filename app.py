import streamlit as st
import pandas as pd
import plotly.express as px

from data_generator import generate_data
from energy_analytics import (
    validate_data,
    calculate_metrics,
    appliance_analysis,
    detect_anomalies
)

st.set_page_config(
    page_title="Smart Energy Intelligence",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Smart Energy Consumption Intelligence")
st.caption(
    "Analyze electricity consumption, costs and unusual usage."
)

st.sidebar.header("Data Settings")

uploaded = st.sidebar.file_uploader(
    "Upload energy data CSV",
    type=["csv"]
)

try:
    if uploaded:
        raw = pd.read_csv(uploaded)
        source = "Uploaded CSV"
    else:
        raw = generate_data()
        source = "Generated demonstration data"

    df = validate_data(raw)

except Exception as exc:
    st.error(f"Unable to process data: {exc}")
    st.stop()

st.sidebar.success(source)

# Electricity tariff
rate = st.sidebar.number_input(
    "Electricity rate (₹ per kWh)",
    min_value=0.0,
    value=8.0,
    step=0.5
)

# Date filter
minimum = df["date"].min().date()
maximum = df["date"].max().date()

date_range = st.sidebar.date_input(
    "Select date range",
    value=(minimum, maximum)
)

if len(date_range) != 2:
    st.info("Select both start and end dates.")
    st.stop()

selected = df[
    (df["date"].dt.date >= date_range[0])
    & (df["date"].dt.date <= date_range[1])
].copy()

if selected.empty:
    st.warning("No records available for this date range.")
    st.stop()

# KPIs
metrics = calculate_metrics(selected, rate)

st.subheader("Energy Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Consumption", f"{metrics['total_units']:,.1f} kWh")
c2.metric("Estimated Bill", f"₹{metrics['estimated_bill']:,.2f}")
c3.metric("Daily Average", f"{metrics['average_daily']:.2f} kWh")
c4.metric("Peak Daily Usage", f"{metrics['peak_daily']:.2f} kWh")

st.divider()

# Daily consumption
st.subheader("Daily Consumption Trend")

daily = (
    selected.groupby("date")["consumption_kwh"]
    .sum().reset_index()
)

fig = px.line(
    daily,
    x="date",
    y="consumption_kwh",
    markers=True,
    title="Daily Electricity Consumption"
)

st.plotly_chart(fig, use_container_width=True)

# Appliance analysis
st.subheader("Appliance-Level Analysis")

analysis = appliance_analysis(selected, rate)

left, right = st.columns(2)

with left:
    fig = px.bar(
        analysis,
        x="appliance",
        y="total_units",
        title="Consumption by Appliance",
        labels={"total_units": "Energy (kWh)"}
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.pie(
        analysis,
        names="appliance",
        values="total_units",
        title="Energy Consumption Share"
    )
    st.plotly_chart(fig, use_container_width=True)

st.dataframe(
    analysis.round(2),
    use_container_width=True,
    hide_index=True
)

# Anomaly detection
st.divider()
st.subheader("🚨 Unusual Consumption Detection")

threshold = st.sidebar.slider(
    "Anomaly sensitivity (Z-score)",
    min_value=1.0,
    max_value=4.0,
    value=2.0,
    step=0.5
)

anomalies = detect_anomalies(selected, threshold)

flagged = anomalies[anomalies["anomaly"]]

if flagged.empty:
    st.success("No unusual consumption days detected.")
else:
    st.warning(
        f"{len(flagged)} unusual consumption day(s) detected."
    )

    st.dataframe(
        flagged.round(2),
        use_container_width=True,
        hide_index=True
    )

# Monthly analysis
st.divider()
st.subheader("Monthly Energy Summary")

monthly_data = selected.copy()

monthly_data["month"] = (
    monthly_data["date"].dt.to_period("M").astype(str)
)

monthly = monthly_data.groupby("month")[
    "consumption_kwh"
].sum().reset_index()

monthly["estimated_bill"] = (
    monthly["consumption_kwh"] * rate
)

st.dataframe(
    monthly.round(2),
    use_container_width=True,
    hide_index=True
)

# Export
st.divider()

st.download_button(
    "Download Energy Analysis CSV",
    data=selected.to_csv(index=False).encode("utf-8"),
    file_name="energy_analysis.csv",
    mime="text/csv"
)

st.caption(
    "Smart Energy Intelligence | Demonstration analytics. "
    "Generated records are synthetic, and bill estimates exclude "
    "fixed charges, taxes and tariff slabs."
)