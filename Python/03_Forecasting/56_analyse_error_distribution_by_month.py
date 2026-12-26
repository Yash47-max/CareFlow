import pandas as pd
from pathlib import Path

# Locate the CareFlow project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define the input and output file paths
INPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_expanding_window_predictions.csv"
OUTPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_error_distribution_by_month.csv"

# Load the existing expanding-window predictions
df = pd.read_csv(INPUT_FILE)

# Convert target_month into a datetime column
df["target_month"] = pd.to_datetime(df["target_month"])

# Extract the calendar month number and name
df["target_month_number"] = df["target_month"].dt.month
df["target_month_name"] = df["target_month"].dt.strftime("%B")

# Group predictions by month, forecast horizon and model
monthly_errors = (
    df.groupby(
        ["target_month_number", "target_month_name", "horizon_months", "model"]
    )
    .agg(
        observations=("error", "count"),
        MAE=("absolute_error", "mean"),
        RMSE=("squared_error", lambda x: (x.mean()) ** 0.5),
        MAPE=("absolute_percentage_error", "mean"),
        mean_error=("error", "mean")
    )
    .reset_index()
)

# Sort chronologically by calendar month
monthly_errors = monthly_errors.sort_values(
    ["target_month_number", "horizon_months", "model"]
)

# Save the monthly error summary
monthly_errors.to_csv(OUTPUT_FILE, index=False)

print("\n--- FORECAST ERROR DISTRIBUTION BY CALENDAR MONTH ---")
print(monthly_errors.to_string(index=False))

print(f"\nSaved: {OUTPUT_FILE}")
