import pandas as pd
from pathlib import Path

# Load the final forecasting dataset
FILE_PATH = Path("../Data/Processed/nhs_rgt_type1_forecasting_series.csv")
df = pd.read_csv(FILE_PATH, parse_dates=["reporting_month"])

df = df.sort_values("reporting_month").reset_index(drop=True)

# Overall attendance statistics
print("\n--- OVERALL ATTENDANCE STATISTICS ---")
print(df["type1_attendances"].describe())

# Year-wise attendance statistics
df["year"] = df["reporting_month"].dt.year

print("\n--- YEAR-WISE ATTENDANCE ---")
print(
    df.groupby("year")["type1_attendances"]
    .agg(["count", "mean", "min", "max"])
    .round(2)
)

# Monthly seasonal pattern
df["month"] = df["reporting_month"].dt.month

print("\n--- MONTH-WISE SEASONAL PATTERN ---")
print(
    df.groupby("month")["type1_attendances"]
    .mean()
    .round(2)
)

# Source-wise statistics
print("\n--- SOURCE-WISE COMPARISON ---")
print(
    df.groupby("data_source")["type1_attendances"]
    .agg(["count", "mean", "min", "max"])
    .round(2)
)

# Month-to-month percentage change
df["monthly_change_pct"] = (
    df["type1_attendances"].pct_change() * 100
)

print("\n--- LARGEST MONTHLY CHANGES ---")
print(
    df.nlargest(5, "monthly_change_pct")[
        ["reporting_month", "type1_attendances", "monthly_change_pct"]
    ].to_string(index=False)
)

print("\n--- LARGEST MONTHLY DECLINES ---")
print(
    df.nsmallest(5, "monthly_change_pct")[
        ["reporting_month", "type1_attendances", "monthly_change_pct"]
    ].to_string(index=False)
)