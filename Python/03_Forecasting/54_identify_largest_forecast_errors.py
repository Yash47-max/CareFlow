
import pandas as pd
from pathlib import Path

# Locate project folders
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data" / "Processed"

# Load existing predictions
df = pd.read_csv(DATA_FOLDER / "nhs_rgt_expanding_window_predictions.csv")

# Select useful columns for investigating errors
columns = [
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

# Find the 10 largest absolute errors for each model and horizon
largest_errors = (
    df.sort_values("absolute_error", ascending=False)
    .groupby(["horizon_months", "model"])
    .head(10)[columns]
    .sort_values(
        ["horizon_months", "model", "absolute_error"],
        ascending=[True, True, False]
    )
)

# Display results
print("\n--- TOP 10 LARGEST FORECAST ERRORS ---")
print(largest_errors.round(2).to_string(index=False))

# Save investigation results
output_path = DATA_FOLDER / "nhs_rgt_largest_forecast_errors.csv"
largest_errors.to_csv(output_path, index=False)

print(f"\nSaved: {output_path}")
print("\nLargest forecast error investigation completed.")
