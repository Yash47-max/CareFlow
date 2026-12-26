
import pandas as pd
from pathlib import Path

# Locate the saved standardised dataset
FILE_PATH = Path("../Data/Processed/nhs_rgt_attendance_test.csv")

# Load the saved CSV
df = pd.read_csv(FILE_PATH, parse_dates=["reporting_month"])

# Basic validation
print("Dataset shape:", df.shape)
print("\nDate range:")
print(df["reporting_month"].min(), "to", df["reporting_month"].max())

print("\nDuplicate months:", df["reporting_month"].duplicated().sum())

# Identify missing months in the monthly timeline
all_months = pd.date_range(
    start=df["reporting_month"].min(),
    end=df["reporting_month"].max(),
    freq="MS"
)

missing_months = all_months.difference(df["reporting_month"])

print("\nExpected monthly records:", len(all_months))
print("Actual monthly records:", len(df))
print("Missing months:", len(missing_months))
print(missing_months.strftime("%Y-%m").tolist())

print("\nMissing values:")
print(df.isnull().sum())

print("\nFirst and last five records:")
print(pd.concat([df.head(), df.tail()]).to_string(index=False))

