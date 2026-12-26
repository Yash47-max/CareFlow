import pandas as pd
from pathlib import Path

# Load the final forecasting dataset
FILE_PATH = Path("../Data/Processed/nhs_rgt_type1_forecasting_series.csv")

df = pd.read_csv(FILE_PATH, parse_dates=["reporting_month"])

# Dataset overview
print("Dataset shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

# Source distribution
print("\nRecords by source:")
print(df["data_source"].value_counts())

# Monthly continuity
all_months = pd.date_range(
    start=df["reporting_month"].min(),
    end=df["reporting_month"].max(),
    freq="MS"
)

missing_months = all_months.difference(df["reporting_month"])

print("\nDate range:")
print(df["reporting_month"].min(), "to", df["reporting_month"].max())

print("\nDuplicate months:", df["reporting_month"].duplicated().sum())
print("Missing months:", len(missing_months))

# Attendance validation
print("\nMissing attendance values:", df["type1_attendances"].isna().sum())
print("Minimum attendance:", df["type1_attendances"].min())
print("Maximum attendance:", df["type1_attendances"].max())

# Source transition check
print("\nLast NHSR records:")
print(
    df[df["data_source"] == "NHSRdatasets"].tail(3).to_string(index=False)
)

print("\nFirst NHS England records after NHSR:")
print(
    df[
        (df["data_source"] == "NHS England provider-level files")
        & (df["reporting_month"] >= "2019-03-01")
    ].head(3).to_string(index=False)
)