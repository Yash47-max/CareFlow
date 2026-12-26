
import pandas as pd
from pathlib import Path

# Locate project folders
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data" / "Processed"

# Load existing expanding-window predictions
df = pd.read_csv(DATA_FOLDER / "nhs_rgt_expanding_window_predictions.csv")

# Analyse signed and absolute error distributions
summary = (
    df.groupby(["horizon_months", "model"])
    .agg(
        observations=("error", "count"),
        mean_error=("error", "mean"),
        median_error=("error", "median"),
        error_std=("error", "std"),
        minimum_error=("error", "min"),
        maximum_error=("error", "max"),
        median_absolute_error=("absolute_error", "median"),
        p75_absolute_error=("absolute_error", lambda x: x.quantile(0.75)),
        p90_absolute_error=("absolute_error", lambda x: x.quantile(0.90)),
        p95_absolute_error=("absolute_error", lambda x: x.quantile(0.95)),
        maximum_absolute_error=("absolute_error", "max")
    )
    .reset_index()
)

# Display results
print("\n--- FORECAST ERROR DISTRIBUTION ---")
print(summary.round(2).to_string(index=False))

# Save results
output_path = DATA_FOLDER / "nhs_rgt_error_distribution_summary.csv"
summary.to_csv(output_path, index=False)

print(f"\nSaved: {output_path}")
print("\nError distribution analysis completed.")
