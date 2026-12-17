import pandas as pd
import numpy as np


REQUIRED_COLUMNS = [
    "date",
    "appliance",
    "power_kw",
    "usage_hours",
    "consumption_kwh"
]


def validate_data(df):
    missing = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing columns: {', '.join(sorted(missing))}"
        )

    data = df[REQUIRED_COLUMNS].copy()

    data["date"] = pd.to_datetime(
        data["date"], errors="coerce"
    )

    numeric_columns = [
        "power_kw",
        "usage_hours",
        "consumption_kwh"
    ]

    for col in numeric_columns:
        data[col] = pd.to_numeric(
            data[col], errors="coerce"
        )

    data = data.dropna(subset=REQUIRED_COLUMNS)

    data = data[
        (data["power_kw"] >= 0)
        & (data["usage_hours"] >= 0)
        & (data["consumption_kwh"] >= 0)
    ].copy()

    if data.empty:
        raise ValueError("No valid energy records found.")

    return data.sort_values("date").reset_index(drop=True)


def calculate_bill(units, rate):
    return units * rate


def calculate_metrics(df, rate):
    total_units = df["consumption_kwh"].sum()

    daily = df.groupby("date")["consumption_kwh"].sum()

    return {
        "total_units": total_units,
        "estimated_bill": calculate_bill(total_units, rate),
        "average_daily": daily.mean(),
        "peak_daily": daily.max(),
        "days_recorded": daily.nunique()
    }


def appliance_analysis(df, rate):
    result = df.groupby("appliance").agg(
        total_units=("consumption_kwh", "sum"),
        total_hours=("usage_hours", "sum")
    ).reset_index()

    total = result["total_units"].sum()

    result["share_percent"] = (
        result["total_units"] / total * 100
        if total > 0 else 0
    )

    result["estimated_cost"] = result["total_units"] * rate

    return result.sort_values(
        "total_units", ascending=False
    )


def detect_anomalies(df, threshold=2.0):
    daily = (
        df.groupby("date")["consumption_kwh"]
        .sum()
        .reset_index()
    )

    mean = daily["consumption_kwh"].mean()
    std = daily["consumption_kwh"].std()

    if pd.isna(std) or std == 0:
        daily["z_score"] = 0.0
    else:
        daily["z_score"] = (
            daily["consumption_kwh"] - mean
        ) / std

    daily["anomaly"] = daily["z_score"] > threshold

    return daily.sort_values(
        "consumption_kwh", ascending=False
    )