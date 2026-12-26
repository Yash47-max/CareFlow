import pandas as pd
from pathlib import Path
import math

# Locate the CareFlow project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define input and output paths
INPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_expanding_window_predictions.csv"
OUTPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_error_concentration_by_horizon.csv"

# Load existing forecast predictions
df = pd.read_csv(INPUT_FILE)

# Store the error concentration results
results = []

# Analyse each model and forecast horizon separately
for (horizon, model), group in df.groupby(["horizon_months", "model"]):

    # Sort absolute errors from largest to smallest
    sorted_errors = group["absolute_error"].sort_values(ascending=False)

    # Calculate how many observations belong to the largest 10%
    top_10_count = math.ceil(len(sorted_errors) * 0.10)

    # Calculate the total absolute error
    total_absolute_error = sorted_errors.sum()

    # Calculate the absolute error contributed by the largest 10%
    top_10_absolute_error = sorted_errors.head(top_10_count).sum()

    # Calculate the percentage contribution of the largest 10%
    top_10_error_share = (
        top_10_absolute_error / total_absolute_error
    ) * 100

    # Store the summary metrics
    results.append({
        "horizon_months": horizon,
        "model": model,
        "observations": len(group),
        "top_10_percent_observations": top_10_count,
        "median_absolute_error": sorted_errors.median(),
        "p90_absolute_error": sorted_errors.quantile(0.90),
        "maximum_absolute_error": sorted_errors.max(),
        "total_absolute_error": total_absolute_error,
        "top_10_percent_error": top_10_absolute_error,
        "top_10_percent_error_share": top_10_error_share
    })

# Convert the results into a DataFrame
summary = pd.DataFrame(results)

# Sort results by forecast horizon and model
summary = summary.sort_values(["horizon_months", "model"])

# Save the results
summary.to_csv(OUTPUT_FILE, index=False)

# Display the results
print("\n--- FORECAST ERROR CONCENTRATION BY HORIZON ---")
print(summary.to_string(index=False))

print(f"\nSaved: {OUTPUT_FILE}")