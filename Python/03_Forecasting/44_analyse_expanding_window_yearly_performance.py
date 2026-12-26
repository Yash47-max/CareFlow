
from pathlib import Path

import numpy as np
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
    / "nhs_rgt_expanding_window_yearly_metrics.csv"
)

# Load expanding-window predictions
df = pd.read_csv(INPUT_FILE)

df["target_month"] = pd.to_datetime(df["target_month"])

# Calculate year-wise forecast errors
df["target_year"] = df["target_month"].dt.year

df["error"] = df["predicted"] - df["actual"]
df["absolute_error"] = df["error"].abs()
df["squared_error"] = df["error"] ** 2

df["absolute_percentage_error"] = (
    df["absolute_error"] / df["actual"].abs()
) * 100

# Group by year, horizon and model
yearly_metrics = (
    df.groupby(["target_year", "horizon_months", "model"])
    .agg(
        observations=("actual", "count"),
        MAE=("absolute_error", "mean"),
        MSE=("squared_error", "mean"),
        MAPE_percent=("absolute_percentage_error", "mean"),
        mean_error=("error", "mean")
    )
    .reset_index()
)

yearly_metrics["RMSE"] = np.sqrt(yearly_metrics["MSE"])

yearly_metrics = yearly_metrics.drop(columns="MSE")

yearly_metrics = yearly_metrics.sort_values(
    ["target_year", "horizon_months", "MAE"]
)

# Save results
yearly_metrics.to_csv(OUTPUT_FILE, index=False)

# Display results
print("\n--- EXPANDING-WINDOW YEARLY PERFORMANCE ---")

print(yearly_metrics.to_string(index=False))

print("\n--- OBSERVATION COUNTS BY YEAR ---")

print(
    df.groupby("target_year")["target_month"]
    .nunique()
    .to_string()
)

print("\nSaved:", OUTPUT_FILE.name)
