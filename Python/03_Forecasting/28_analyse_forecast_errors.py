import pandas as pd
from pathlib import Path

# Load baseline forecast predictions
FILE_PATH = Path("../Data/Processed/nhs_rgt_baseline_predictions.csv")
df = pd.read_csv(FILE_PATH)

# Calculate forecast errors
df["error"] = df["predicted"] - df["actual"]

# Calculate absolute errors
df["absolute_error"] = df["error"].abs()

# Summarise errors by model and forecast horizon
summary = (
    df.groupby(["horizon_months", "model"])
    .agg(
        mean_error=("error", "mean"),
        MAE=("absolute_error", "mean"),
        maximum_error=("absolute_error", "max"),
        minimum_error=("absolute_error", "min")
    )
    .reset_index()
)

# Display results
print("\n--- FORECAST ERROR ANALYSIS ---")
print(summary.round(2).to_string(index=False))

# Save the analysis
OUTPUT_PATH = Path("../Data/Processed/nhs_rgt_forecast_error_analysis.csv")
summary.to_csv(OUTPUT_PATH, index=False)

print("\nAnalysis saved:", OUTPUT_PATH)