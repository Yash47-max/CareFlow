import pandas as pd
from pathlib import Path

# Locate the CareFlow project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Input file containing the combined monthly attendance series
INPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_type1_forecasting_series.csv"
)

# Load the actual attendance series
df = pd.read_csv(INPUT_FILE)

# Convert reporting month into datetime
df["reporting_month"] = pd.to_datetime(df["reporting_month"])

# Ensure attendance values are numeric
df["type1_attendances"] = pd.to_numeric(
    df["type1_attendances"],
    errors="coerce"
)

# Sort records chronologically
df = df.sort_values("reporting_month").reset_index(drop=True)

# Calculate month-to-month attendance changes
df["monthly_change"] = df["type1_attendances"].diff()

# Calculate month-to-month percentage changes
df["monthly_change_pct"] = (
    df["type1_attendances"].pct_change() * 100
)

# Calculate year-over-year attendance changes
df["previous_year_attendance"] = (
    df["type1_attendances"].shift(12)
)

df["year_over_year_change"] = (
    df["type1_attendances"]
    - df["previous_year_attendance"]
)

df["year_over_year_change_pct"] = (
    df["type1_attendances"]
    .div(df["previous_year_attendance"])
    .sub(1)
    * 100
)

# Months associated with large forecast errors
target_months = [
    "2020-08-01",
    "2021-01-01",
    "2021-02-01",
    "2021-03-01",
    "2021-04-01",
    "2021-05-01",
    "2021-06-01",
    "2021-07-01",
    "2022-03-01"
]

# Convert target months into datetime
target_months = pd.to_datetime(target_months)

# Collect attendance history around each target month
selected_records = []

for target in target_months:

    # Inspect three months before and three months after
    start = target - pd.DateOffset(months=3)
    end = target + pd.DateOffset(months=3)

    window = df[
        (df["reporting_month"] >= start)
        & (df["reporting_month"] <= end)
    ].copy()

    # Identify the forecast-error target month
    window["error_target_month"] = target

    selected_records.append(window)

# Combine all selected periods
result = pd.concat(selected_records, ignore_index=True)

# Select relevant columns for analysis
result = result[
    [
        "error_target_month",
        "reporting_month",
        "type1_attendances",
        "monthly_change",
        "monthly_change_pct",
        "year_over_year_change",
        "year_over_year_change_pct"
    ]
]

# Remove duplicate rows caused by overlapping windows
result = result.drop_duplicates(
    subset=["reporting_month"]
).sort_values("reporting_month")

# Display the attendance history
print("\n--- ACTUAL ATTENDANCE AROUND LARGE-ERROR PERIODS ---")

print(
    result.to_string(
        index=False,
        formatters={
            "monthly_change_pct": lambda x: f"{x:.2f}%",
            "year_over_year_change_pct": lambda x: (
                f"{x:.2f}%" if pd.notna(x) else "N/A"
            )
        }
    )
)

# Save the inspection results
OUTPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_attendance_around_large_errors.csv"
)

result.to_csv(OUTPUT_FILE, index=False)

print(f"\nSaved: {OUTPUT_FILE}")