
# ⚡ Smart Energy Consumption & Cost Intelligence

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Pandas](https://img.shields.io/badge/Pandas-Analytics-purple)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-blue)
![Status](https://img.shields.io/badge/Status-Completed-success)

## Overview

Smart Energy Consumption & Cost Intelligence is an
interactive Python dashboard designed to analyze
electricity consumption, estimate energy costs,
and identify unusual usage patterns.

It provides appliance-level analysis and
consumption insights through interactive charts.

## Problem Statement

Electricity usage can increase unexpectedly due
to inefficient appliance usage and consumption
patterns.

This project helps users understand where
electricity is consumed and identify unusually
high-consumption days.

## Features

- Total electricity consumption monitoring
- Estimated electricity bill calculation
- Daily and monthly consumption trends
- Appliance-level energy analysis
- Appliance consumption share
- Average and peak daily consumption
- Statistical anomaly detection
- CSV data upload
- Downloadable analysis reports

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Dashboard |
| Pandas | Data processing |
| NumPy | Numerical calculations |
| Plotly | Interactive charts |

## Project Architecture

```text
Energy Data
    |
    v
Data Validation
    |
    v
Consumption Analysis
    |
    v
Cost Calculation
    |
    v
Anomaly Detection
    |
    v
Interactive Dashboard
    |
    v
CSV Export
```

## Methodology

### 1. Energy Consumption

Energy consumption is calculated using:

Energy (kWh) = Power (kW) × Usage Time (Hours)

### 2. Electricity Cost

Estimated Cost = Total Consumption × Electricity Rate

### 3. Appliance Analysis

Consumption is grouped by appliance to
identify major contributors to electricity usage.

### 4. Anomaly Detection

The project uses the Z-score method to identify
days with unusually high electricity consumption.

Z-score = (Daily Usage - Mean Usage) / Standard Deviation

Days exceeding the selected positive threshold
are flagged for investigation.

## Dataset Structure

| Column | Description |
|---|---|
| date | Consumption date |
| appliance | Appliance name |
| power_kw | Appliance power rating |
| usage_hours | Daily usage duration |
| consumption_kwh | Energy consumed |

## Installation

Clone the repository:

```bash
git clone https://github.com/ayushman-ece/smart-energy-intelligence.git
cd smart-energy-intelligence
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

## Sample Data

Synthetic demonstration data is generated
automatically when no CSV is uploaded.

Users can upload their own data using
the documented column structure.

## Limitations

- Demonstration data is synthetic.
- Electricity rates are user-configurable.
- Bill estimates exclude fixed charges, taxes
  and tariff slabs.
- Anomaly detection uses a statistical threshold.
- The dashboard does not connect to smart meters.

## Future Improvements

- Smart meter integration
- Real-time energy monitoring
- Appliance usage forecasting
- Electricity tariff slab calculations
- Carbon emission estimation
- Machine learning-based anomaly detection

## Author

**Ayushman Tiwari**

GitHub: [@ayushman-ece](https://github.com/ayushman-ece)

---

⭐ If you find this project useful,
consider starring the repository.
