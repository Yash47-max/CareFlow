import pandas as pd
from pathlib import Path

# Load baseline predictions
FILE_PATH = Path(
    "../Data/Processed/nhs_rgt_baseline_predictions.csv"
)
df = pd.read_csv(FILE_PATH)

# Convert target month to datetime
df["target_month"] = pd.to_datetime(df["target_month"])

# Extract target year
df["target_year"] = df["target_month"].dt.year

# Calculate forecast errors
df["error"] = df["predicted"] - df["actual"]
df["absolute_error"] = df["error"].abs()

# Group performance by year, horizon and model
summary = (
    df.groupby(["target_year", "horizon_months", "model"])
    .agg(
        observations=("actual", "count"),
        MAE=("absolute_error", "mean"),
        mean_error=("error", "mean")
    )
    .reset_index()
)

# Display results
print("\n--- FORECAST PERFORMANCE BY YEAR ---")
print(summary.round(2).to_string(index=False))

# Save results
OUTPUT_PATH = Path(
    "../Data/Processed/nhs_rgt_forecast_errors_by_year.csv"
)
summary.to_csv(OUTPUT_PATH, index=False)

print("\nAnalysis saved:", OUTPUT_PATH)