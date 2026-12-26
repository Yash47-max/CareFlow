import pandas as pd
from pathlib import Path

# Load the complete forecasting dataset
FILE_PATH = Path(
    "../Data/Processed/nhs_rgt_type1_forecasting_series.csv"
)
df = pd.read_csv(FILE_PATH)

# Convert reporting month to datetime
df["reporting_month"] = pd.to_datetime(df["reporting_month"])

# Extract year and month number
df["year"] = df["reporting_month"].dt.year
df["month"] = df["reporting_month"].dt.month

# Keep 2025 and 2026 attendance values
comparison = df[df["year"].isin([2025, 2026])]

# Arrange years side by side for each month
pivot_df = comparison.pivot(
    index="month",
    columns="year",
    values="type1_attendances"
)

# Compare 2026 with 2025
pivot_df["attendance_change"] = (
    pivot_df[2026] - pivot_df[2025]
)

pivot_df["growth_percent"] = (
    pivot_df["attendance_change"] / pivot_df[2025]
) * 100

# Display monthly comparison
print("\n--- YEAR-OVER-YEAR ATTENDANCE GROWTH ---")
print(pivot_df.round(2).to_string())

# Calculate average growth across matched months
valid = pivot_df.dropna(subset=[2025, 2026])

average_growth = (
    (valid[2026].sum() / valid[2025].sum()) - 1
) * 100

print("\nMatched months:", len(valid))
print(f"Overall attendance growth: {average_growth:.2f}%")

# Save results
OUTPUT_PATH = Path(
    "../Data/Processed/nhs_rgt_year_over_year_growth.csv"
)

pivot_df.to_csv(OUTPUT_PATH)

print("\nAnalysis saved:", OUTPUT_PATH)