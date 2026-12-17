import numpy as np
import pandas as pd


def generate_data(days=90, seed=42):
    rng = np.random.default_rng(seed)

    appliances = {
        "Air Conditioner": (1.5, 6),
        "Refrigerator": (0.15, 12),
        "Washing Machine": (0.8, 1),
        "Television": (0.12, 5),
        "Lights": (0.06, 7),
        "Computer": (0.2, 6),
        "Water Heater": (2.0, 1)
    }

    dates = pd.date_range(
        end=pd.Timestamp.today().normalize(),
        periods=days,
        freq="D"
    )

    rows = []

    for date in dates:
        for appliance, (power, hours) in appliances.items():
            actual_hours = max(
                0,
                rng.normal(hours, hours * 0.15)
            )

            # Slightly higher usage on weekends.
            if date.dayofweek >= 5:
                actual_hours *= 1.1

            # Simulated occasional high-consumption days.
            if rng.random() < 0.025:
                actual_hours *= 1.8

            energy = power * actual_hours

            rows.append({
                "date": date,
                "appliance": appliance,
                "power_kw": power,
                "usage_hours": round(actual_hours, 2),
                "consumption_kwh": round(energy, 3)
            })

    return pd.DataFrame(rows)