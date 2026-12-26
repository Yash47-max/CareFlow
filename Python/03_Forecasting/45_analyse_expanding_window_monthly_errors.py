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
    / "nhs_rgt_expanding_window_monthly_errors.csv"
)

# Load predictions
df = pd.read_csv(INPUT_FILE)

df["target_month"] = pd.to_datetime(df["target_month"])

# Extract calendar month
df["target_month_number"] = df["target_month"].dt.month
df["target_month_name"] = df["target_month"].dt.strftime("%B")

# Calculate errors
df["error"] = df["predicted"] - df["actual"]
df["absolute_error"] = df["error"].abs()
df["squared_error"] = df["error"] ** 2

# Group by calendar month, horizon and model
monthly_metrics = (
    df.groupby([
        "target_month_number",
        "target_month_name",
        "horizon_months",
        "model"
    ])
    .agg(
        observations=("actual", "count"),
        MAE=("absolute_error", "mean"),
        MSE=("squared_error", "mean"),
        mean_error=("error", "mean")
    )
    .reset_index()
)

monthly_metrics["RMSE"] = np.sqrt(monthly_metrics["MSE"])
monthly_metrics = monthly_metrics.drop(columns="MSE")

monthly_metrics = monthly_metrics.sort_values(
    ["target_month_number", "horizon_months", "MAE"]
)

# Save results
monthly_metrics.to_csv(OUTPUT_FILE, index=False)

print("\n--- EXPANDING-WINDOW MONTHLY ERROR ANALYSIS ---")
print(monthly_metrics.to_string(index=False))

print("\nSaved:", OUTPUT_FILE.name)