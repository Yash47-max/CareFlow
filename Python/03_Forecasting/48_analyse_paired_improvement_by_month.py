
import pandas as pd
from pathlib import Path

# Define project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_expanding_window_predictions.csv"
OUTPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_paired_improvement_by_month.csv"

# Load expanding-window predictions
df = pd.read_csv(INPUT_FILE, parse_dates=["target_month"])

# Pivot absolute errors to compare both models on identical observations
paired = df.pivot(
    index=["target_month", "horizon_months"],
    columns="model",
    values="absolute_error"
).reset_index()

# Calculate paired improvement: positive means Holt-Winters performed better
paired["paired_improvement"] = (
    paired["3-month Moving Average"] - paired["Holt-Winters Additive"]
)

# Extract calendar month details
paired["calendar_month"] = paired["target_month"].dt.month
paired["month_name"] = paired["target_month"].dt.strftime("%B")

# Identify the winning model
paired["winner"] = paired["paired_improvement"].apply(
    lambda value: "Holt-Winters Win" if value > 0
    else "Moving Average Win" if value < 0
    else "Tie"
)

# Summarise results by calendar month and forecast horizon
monthly_summary = (
    paired.groupby(["calendar_month", "month_name", "horizon_months"])
    .agg(
        paired_observations=("paired_improvement", "count"),
        holt_winters_wins=("winner", lambda x: (x == "Holt-Winters Win").sum()),
        moving_average_wins=("winner", lambda x: (x == "Moving Average Win").sum()),
        mean_paired_improvement=("paired_improvement", "mean"),
        median_paired_improvement=("paired_improvement", "median")
    )
    .reset_index()
    .sort_values(["calendar_month", "horizon_months"])
)

print("\n--- PAIRED IMPROVEMENT BY CALENDAR MONTH ---")
print(monthly_summary.to_string(index=False))

# Calculate overall model wins for each calendar month
monthly_wins = (
    paired.groupby(["calendar_month", "month_name", "winner"])
    .size()
    .unstack(fill_value=0)
    .reset_index()
    .sort_values("calendar_month")
)

print("\n--- OVERALL MONTHLY WIN COUNTS ---")
print(monthly_wins.to_string(index=False))

# Save monthly comparison
monthly_summary.to_csv(OUTPUT_FILE, index=False)

print(f"\nSaved: {OUTPUT_FILE.name}")
