import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load the verified forecasting dataset
FILE_PATH = Path("../Data/Processed/nhs_rgt_type1_forecasting_series.csv")
df = pd.read_csv(FILE_PATH, parse_dates=["reporting_month"])

df = df.sort_values("reporting_month").reset_index(drop=True)

# Calculate 12-month rolling average
df["rolling_12m"] = (
    df["type1_attendances"].rolling(window=12).mean()
)

# Create the time-series chart
plt.figure(figsize=(14, 6))

plt.plot(
    df["reporting_month"],
    df["type1_attendances"],
    label="Monthly Type 1 attendances",
    linewidth=1.5
)

plt.plot(
    df["reporting_month"],
    df["rolling_12m"],
    label="12-month rolling average",
    linewidth=2.5
)

# Highlight the NHSR bridge period
plt.axvspan(
    pd.Timestamp("2016-04-01"),
    pd.Timestamp("2019-03-01"),
    alpha=0.15,
    label="NHSR data period"
)

# Mark the COVID-era disruption period
plt.axvspan(
    pd.Timestamp("2020-03-01"),
    pd.Timestamp("2021-12-01"),
    alpha=0.10,
    label="COVID-era period"
)

plt.title("RGT Monthly Type 1 A&E Attendances (2015–2026)")
plt.xlabel("Reporting Month")
plt.ylabel("Type 1 Attendances")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.show()