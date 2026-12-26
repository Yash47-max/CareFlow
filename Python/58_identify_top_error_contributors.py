import pandas as pd
from pathlib import Path
import math

# Locate the CareFlow project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Define input and output paths
INPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_expanding_window_predictions.csv"
OUTPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_top_error_contributors.csv"

# Load the existing forecast predictions
df = pd.read_csv(INPUT_FILE)

# Convert target and forecast origin columns into dates
df["target_month"] = pd.to_datetime(df["target_month"])
df["forecast_origin"] = pd.to_datetime(df["forecast_origin"])

# Store the largest error records
top_errors = []

# Analyse each model and forecast horizon separately
for (horizon, model), group in df.groupby(["horizon_months", "model"]):

    # Calculate the number of records in the largest 10%
    top_count = math.ceil(len(group) * 0.10)

    # Select the predictions with the largest absolute errors
    largest = group.nlargest(top_count, "absolute_error").copy()

    # Add the selected records to the results
    top_errors.append(largest)

# Combine all selected records
result = pd.concat(top_errors, ignore_index=True)

# Select useful columns for investigation
result = result[
    [
        "target_month",
        "forecast_origin",
        "horizon_months",
        "model",
        "actual",
        "predicted",
        "error",
        "absolute_error",
        "absolute_percentage_error"
    ]
]

# Sort by horizon, model and largest error
result = result.sort_values(
    ["horizon_months", "model", "absolute_error"],
    ascending=[True, True, False]
)

# Save the results
result.to_csv(OUTPUT_FILE, index=False)

# Display the results
print("\n--- TOP 10% LARGEST FORECAST ERRORS ---")
print(result.to_string(index=False))

print(f"\nTotal selected predictions: {len(result)}")
print(f"Saved: {OUTPUT_FILE}")