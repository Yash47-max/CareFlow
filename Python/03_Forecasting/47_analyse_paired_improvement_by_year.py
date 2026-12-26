
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_expanding_window_predictions.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_paired_improvement_by_year.csv"
)

# Load predictions
df = pd.read_csv(INPUT_FILE)

df["target_month"] = pd.to_datetime(df["target_month"])

# Calculate absolute forecast errors
df["absolute_error"] = (
    df["predicted"] - df["actual"]
).abs()

# Keep only the columns needed for comparison
comparison = df.pivot(
    index=["target_month", "horizon_months"],
    columns="model",
    values="absolute_error"
).reset_index()

# Calculate paired improvement
# Positive value means Holt-Winters has lower absolute error
comparison["paired_improvement"] = (
    comparison["3-month Moving Average"]
    - comparison["Holt-Winters Additive"]
)

comparison["target_year"] = comparison["target_month"].dt.year

# Identify the winner for each paired forecast
comparison["winner"] = comparison["paired_improvement"].apply(
    lambda value:
        "Holt-Winters Win" if value > 0
        else "Moving Average Win" if value < 0
        else "Tie"
)

# Summarise performance by year and horizon
summary = (
    comparison
    .groupby(["target_year", "horizon_months"])
    .agg(
        paired_observations=("paired_improvement", "count"),
        holt_winters_wins=(
            "winner",
            lambda values: (values == "Holt-Winters Win").sum()
        ),
        moving_average_wins=(
            "winner",
            lambda values: (values == "Moving Average Win").sum()
        ),
        mean_paired_improvement=("paired_improvement", "mean"),
        median_paired_improvement=("paired_improvement", "median")
    )
    .reset_index()
)

# Save results
summary.to_csv(OUTPUT_FILE, index=False)

# Display results
print("\n--- PAIRED IMPROVEMENT BY YEAR ---")
print(summary.to_string(index=False))

print("\n--- OVERALL YEARLY WIN COUNTS ---")

yearly_wins = (
    comparison
    .groupby(["target_year", "winner"])
    .size()
    .unstack(fill_value=0)
)

print(yearly_wins.to_string())

print("\nSaved:", OUTPUT_FILE.name)
