
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_rolling_12_month_performance.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_rolling_forecast_bias.csv"
)

df = pd.read_csv(INPUT_FILE, parse_dates=["target_month"])

# Classify each rolling window according to its average forecast error.
df["bias_direction"] = df["rolling_mean_error"].apply(
    lambda value: "Underprediction" if value < 0
    else "Overprediction" if value > 0
    else "No Average Bias"
)

# Summarise bias behaviour for each model and forecast horizon.
summary = (
    df.groupby(["model", "horizon_months"])
    .agg(
        rolling_windows=("rolling_mean_error", "count"),
        mean_rolling_bias=("rolling_mean_error", "mean"),
        median_rolling_bias=("rolling_mean_error", "median"),
        minimum_rolling_bias=("rolling_mean_error", "min"),
        maximum_rolling_bias=("rolling_mean_error", "max"),
        underprediction_windows=(
            "bias_direction",
            lambda x: (x == "Underprediction").sum()
        ),
        overprediction_windows=(
            "bias_direction",
            lambda x: (x == "Overprediction").sum()
        )
    )
    .reset_index()
)

print("\n--- ROLLING FORECAST BIAS SUMMARY ---")
print(summary.to_string(index=False))

# Display the latest rolling bias for each model and horizon.
latest = (
    df.sort_values("target_month")
    .groupby(["model", "horizon_months"])
    .tail(1)
    .sort_values(["horizon_months", "model"])
)

print("\n--- LATEST ROLLING FORECAST BIAS ---")
print(
    latest[
        [
            "target_month",
            "model",
            "horizon_months",
            "rolling_mean_error"
        ]
    ].to_string(index=False)
)

summary.to_csv(OUTPUT_FILE, index=False)

print(f"\nSaved: {OUTPUT_FILE.name}")
