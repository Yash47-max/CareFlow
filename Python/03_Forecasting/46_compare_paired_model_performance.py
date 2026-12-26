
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

PAIRED_OUTPUT = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_paired_model_comparison.csv"
)

SUMMARY_OUTPUT = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_paired_model_summary.csv"
)

# Load predictions
df = pd.read_csv(INPUT_FILE)

# Calculate absolute forecast errors
df["absolute_error"] = (
    df["predicted"] - df["actual"]
).abs()

# Keep only the absolute errors and align both models
paired = df.pivot(
    index=["target_month", "horizon_months"],
    columns="model",
    values="absolute_error"
).reset_index()

# Rename model columns
paired = paired.rename(columns={
    "Holt-Winters Additive": "holt_winters_absolute_error",
    "3-month Moving Average": "moving_average_absolute_error"
})

# Calculate paired improvement
paired["improvement"] = (
    paired["moving_average_absolute_error"]
    - paired["holt_winters_absolute_error"]
)

# Positive percentage means Holt-Winters reduced the error
paired["improvement_percent"] = (
    paired["improvement"]
    / paired["moving_average_absolute_error"]
) * 100

# Classify each paired forecast
paired["result"] = "Tie"

paired.loc[paired["improvement"] > 0, "result"] = "Holt-Winters Win"

paired.loc[paired["improvement"] < 0, "result"] = "Moving Average Win"

# Save paired results
paired.to_csv(PAIRED_OUTPUT, index=False)

# Summarise paired performance
summary_rows = []

groups = [
    (f"{horizon}-month horizon", group)
    for horizon, group in paired.groupby("horizon_months")
]

groups.append(("All horizons combined", paired))

for label, group in groups:

    hw_mae = group["holt_winters_absolute_error"].mean()
    ma_mae = group["moving_average_absolute_error"].mean()

    improvement = ma_mae - hw_mae

    improvement_percent = (
        improvement / ma_mae
    ) * 100

    summary_rows.append({
        "evaluation_group": label,
        "paired_observations": len(group),
        "holt_winters_wins": (
            group["result"] == "Holt-Winters Win"
        ).sum(),
        "moving_average_wins": (
            group["result"] == "Moving Average Win"
        ).sum(),
        "ties": (
            group["result"] == "Tie"
        ).sum(),
        "holt_winters_MAE": hw_mae,
        "moving_average_MAE": ma_mae,
        "MAE_reduction": improvement,
        "MAE_reduction_percent": improvement_percent,
        "median_paired_improvement": group["improvement"].median()
    })

summary = pd.DataFrame(summary_rows)

summary.to_csv(SUMMARY_OUTPUT, index=False)

# Display results
print("\n--- PAIRED MODEL COMPARISON ---")
print(summary.to_string(index=False))

print("\n--- PAIRED IMPROVEMENT DISTRIBUTION ---")

print(
    paired.groupby(["horizon_months", "result"])
    .size()
    .unstack(fill_value=0)
    .to_string()
)

print("\n--- OUTPUT FILES ---")
print(PAIRED_OUTPUT.name)
print(SUMMARY_OUTPUT.name)
