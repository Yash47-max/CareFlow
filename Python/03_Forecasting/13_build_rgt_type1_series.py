
import pandas as pd
import pyreadr
from pathlib import Path

# Locate project folders
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "Data" / "Raw" / "NHS_England_AE"
PROCESSED_PATH = PROJECT_ROOT / "Data" / "Processed"

# Read our existing standardised NHS England dataset
standard_data = pd.read_csv(
    PROCESSED_PATH / "nhs_rgt_attendance_test.csv"
)

standard_data["reporting_month"] = pd.to_datetime(
    standard_data["reporting_month"]
)

# Keep the months outside the NHSR coverage period
official_data = standard_data[
    (standard_data["reporting_month"] <= "2016-03-01")
    | (standard_data["reporting_month"] >= "2019-03-01")
].copy()

# Keep only the columns needed for forecasting
official_data = official_data[[
    "provider_code",
    "provider_name",
    "reporting_month",
    "type1_attendances"
]].copy()

official_data["data_source"] = "NHS England provider-level files"

# Read the NHSR RDA dataset
rda_result = pyreadr.read_r(
    DATA_PATH / "ae_attendances.rda"
)

rda_data = next(iter(rda_result.values()))
print("\n--- NHSR DATA DIAGNOSTICS ---")
print("Shape:", rda_data.shape)
print("Columns:", rda_data.columns.tolist())

print("\nData types:")
print(rda_data.dtypes)

print("\nProvider codes:")
print(rda_data["org_code"].unique()[:10])

print("\nType values:")
print(rda_data["type"].unique())

print("\nRGT records:")
print(rda_data[rda_data["org_code"] == "RGT"].head())

# Select RGT Type 1 records from April 2016 to February 2019
nhsr_data = rda_data[
    (rda_data["org_code"] == "RGT")
    & (rda_data["type"].astype(str) == "1")
].copy()

nhsr_data["reporting_month"] = pd.to_datetime(
    nhsr_data["period"]
)

nhsr_data = nhsr_data[
    (nhsr_data["reporting_month"] >= "2016-04-01")
    & (nhsr_data["reporting_month"] <= "2019-02-01")
].copy()

# Prepare the same structure as the official dataset
nhsr_data = nhsr_data[[
    "org_code",
    "reporting_month",
    "attendances"
]].rename(columns={
    "org_code": "provider_code",
    "attendances": "type1_attendances"
})

nhsr_data["provider_name"] = standard_data["provider_name"].iloc[0]
nhsr_data["data_source"] = "NHSRdatasets"

# Combine both sources
forecast_data = pd.concat(
    [official_data, nhsr_data],
    ignore_index=True
)

# Sort records by month
forecast_data = forecast_data.sort_values(
    "reporting_month"
).reset_index(drop=True)

# Check data quality
print("Dataset shape:", forecast_data.shape)
print("Duplicate months:", forecast_data["reporting_month"].duplicated().sum())
print("Missing Type 1 values:", forecast_data["type1_attendances"].isna().sum())
print("Date range:",
      forecast_data["reporting_month"].min(),
      "to",
      forecast_data["reporting_month"].max())

print("\nRecords by source:")
print(forecast_data["data_source"].value_counts())

# Save the forecasting dataset
output_file = PROCESSED_PATH / "nhs_rgt_type1_forecasting_series.csv"

forecast_data.to_csv(output_file, index=False)

print("\nSaved successfully:", output_file)
print("\nFirst 5 records:")
print(forecast_data.head())

print("\nLast 5 records:")
print(forecast_data.tail())

# Check whether any calendar months are missing
all_months = pd.date_range(
    start=forecast_data["reporting_month"].min(),
    end=forecast_data["reporting_month"].max(),
    freq="MS"
)

existing_months = pd.DatetimeIndex(
    forecast_data["reporting_month"]
)

missing_months = all_months.difference(existing_months)

print("\nExpected monthly records:", len(all_months))
print("Actual monthly records:", len(existing_months))
print("Missing months:", len(missing_months))

print("\nFirst 20 missing months:")
print(missing_months[:20].strftime("%Y-%m").tolist())