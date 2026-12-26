import pandas as pd
from pathlib import Path

# Load baseline predictions
FILE_PATH = Path(
    "../Data/Processed/nhs_rgt_baseline_predictions.csv"
)
df = pd.read_csv(FILE_PATH)

# Keep Seasonal Naive predictions at 1-month horizon
# Each target month appears once in this selection
df = df[
    (df["model"] == "Seasonal Naive") &
    (df["horizon_months"] == 1)
].copy()

# Convert target month to datetime
df["target_month"] = pd.to_datetime(df["target_month"])

# Extract year and month
df["target_year"] = df["target_month"].dt.year
df["month_name"] = df["target_month"].dt.strftime("%b")

# Calculate forecast error
df["error"] = df["predicted"] - df["actual"]

# Calculate percentage error
df["percentage_error"] = (
    df["error"] / df["actual"]
) * 100

# Display monthly comparison
print("\n--- SEASONAL NAIVE MONTHLY PERFORMANCE ---")

print(
    df[
        [
            "target_month",
            "actual",
            "predicted",
            "error",
            "percentage_error"
        ]
    ].round(2).to_string(index=False)
)

# Summarise performance by year
yearly_summary = (
    df.groupby("target_year")
    .agg(
        months=("actual", "count"),
        average_actual=("actual", "mean"),
        average_predicted=("predicted", "mean"),
        MAE=("error", lambda x: x.abs().mean()),
        mean_error=("error", "mean")
    )
    .reset_index()
)

print("\n--- SEASONAL NAIVE YEARLY SUMMARY ---")
print(yearly_summary.round(2).to_string(index=False))

# Save monthly analysis
OUTPUT_PATH = Path(
    "../Data/Processed/nhs_rgt_seasonal_naive_investigation.csv"
)

df.to_csv(OUTPUT_PATH, index=False)

print("\nAnalysis saved:", OUTPUT_PATH)