import pandas as pd
from pathlib import Path

# Locate the CareFlow project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define input files
PREDICTIONS_FILE = (
    PROJECT_ROOT / "Data" / "Processed"
    / "nhs_rgt_expanding_window_predictions.csv"
)

ATTENDANCE_FILE = (
    PROJECT_ROOT / "Data" / "Processed"
    / "nhs_rgt_type1_forecasting_series.csv"
)

# Load forecast predictions and actual attendance data
predictions = pd.read_csv(PREDICTIONS_FILE)
attendance = pd.read_csv(ATTENDANCE_FILE)

# Convert date columns into datetime
predictions["target_month"] = pd.to_datetime(
    predictions["target_month"]
)

attendance["reporting_month"] = pd.to_datetime(
    attendance["reporting_month"]
)

# Ensure attendance values are numeric
attendance["type1_attendances"] = pd.to_numeric(
    attendance["type1_attendances"],
    errors="coerce"
)

# Sort actual attendance chronologically
attendance = attendance.sort_values("reporting_month")

# Calculate actual month-to-month percentage changes
attendance["monthly_change_pct"] = (
    attendance["type1_attendances"].pct_change() * 100
)

# Keep only the required attendance columns
attendance = attendance[
    ["reporting_month", "monthly_change_pct"]
]

# Attach actual attendance changes to forecast predictions
df = predictions.merge(
    attendance,
    left_on="target_month",
    right_on="reporting_month",
    how="left"
)

# Remove rows without a valid monthly change
df = df.dropna(subset=["monthly_change_pct"]).copy()

# Calculate the absolute monthly percentage change
df["absolute_monthly_change_pct"] = (
    df["monthly_change_pct"].abs()
)

# Classify months using the 10% descriptive threshold
df["change_category"] = df[
    "absolute_monthly_change_pct"
].apply(
    lambda x: (
        "Large change (>=10%)"
        if x >= 10
        else "Smaller change (<10%)"
    )
)

# Calculate error metrics for each model, horizon and category
summary = (
    df.groupby(
        ["horizon_months", "model", "change_category"]
    )
    .agg(
        observations=("absolute_error", "count"),
        mean_absolute_error=("absolute_error", "mean"),
        rmse=("squared_error", lambda x: x.mean() ** 0.5),
        mean_error=("error", "mean"),
        mean_attendance_change_pct=(
            "absolute_monthly_change_pct", "mean"
        )
    )
    .reset_index()
)

# Calculate Spearman correlation between attendance changes
# and absolute forecast errors for each model and horizon
correlations = []

for (horizon, model), group in df.groupby(
    ["horizon_months", "model"]
):
    correlation = group[
        ["absolute_monthly_change_pct", "absolute_error"]
    ].corr(method="spearman").iloc[0, 1]

    correlations.append({
        "horizon_months": horizon,
        "model": model,
        "spearman_correlation": correlation
    })

correlation_summary = pd.DataFrame(correlations)

# Save both analytical outputs
summary.to_csv(
    PROJECT_ROOT / "Data" / "Processed"
    / "nhs_rgt_error_by_attendance_change.csv",
    index=False
)

correlation_summary.to_csv(
    PROJECT_ROOT / "Data" / "Processed"
    / "nhs_rgt_error_change_correlations.csv",
    index=False
)

# Display results
print("\n--- ERROR METRICS BY ATTENDANCE CHANGE ---")
print(summary.to_string(index=False))

print("\n--- SPEARMAN CORRELATION ---")
print(correlation_summary.to_string(index=False))

print("\nAnalysis completed successfully.")