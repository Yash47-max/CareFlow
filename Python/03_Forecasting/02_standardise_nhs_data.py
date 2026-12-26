
import pandas as pd
from pathlib import Path

DATA_PATH = Path("../Data/Raw/NHS_England_AE")

# 1. Read June 2015
june = pd.read_excel(
    DATA_PATH / "June_2015_provider_data.xlsx",
    sheet_name="A&E Data",
    header=15
)

june = june.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

june["reporting_month"] = "2015-06-01"

# Read July 2015 provider data
july = pd.read_excel(
    Path("../Data/Raw/NHS_England_AE/July-2015-AE-by-provider-NI2eY.xls"),
    sheet_name="A&E Data",
    header=15
)

# Standardise column names
july = july.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

# Keep Cambridge University Hospitals only
july = july[july["provider_code"] == "RGT"].copy()

# Add reporting month
july["reporting_month"] = "2015-07-01"

# Read August 2015 provider data
august = pd.read_excel(
    Path("../Data/Raw/NHS_England_AE/August-2015-AE-by-provider-783w5.xls"),
    sheet_name="A&E Data",
    header=15
)

# Standardise column names
august = august.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

# Keep Cambridge University Hospitals only
august = august[august["provider_code"] == "RGT"].copy()

# Add reporting month
august["reporting_month"] = "2015-08-01"

# Read September 2015 provider data
september = pd.read_excel(
    DATA_PATH / "September-2015-AE-by-provider-MyuJm.xls",
    sheet_name="A&E Data",
    header=15
)

# Rename columns to the standard format
september = september.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

# Keep only Cambridge University Hospitals
september = september[september["provider_code"] == "RGT"].copy()

# Add reporting month
september["reporting_month"] = "2015-09-01"

# Read October 2015 provider data
october = pd.read_excel(
    DATA_PATH / "October-2015-AE-by-provider-nK5yY.xls",
    sheet_name="A&E Data",
    header=15
)

october = october.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

october = october[october["provider_code"] == "RGT"].copy()
october["reporting_month"] = "2015-10-01"

# Read November 2015 provider data
november_2015 = pd.read_excel(
    DATA_PATH / "November-2015-AE-by-provider-3y91s.xls",
    sheet_name="A&E Data",
    header=15
)

november_2015 = november_2015.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

november_2015 = november_2015[
    november_2015["provider_code"] == "RGT"
].copy()

november_2015["reporting_month"] = "2015-11-01"

# Read December 2015 provider data
december_2015 = pd.read_excel(
    DATA_PATH / "December-2015-AE-by-provider-bo8U1-1.xls",
    sheet_name="A&E Data",
    header=15
)

december_2015 = december_2015.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

december_2015 = december_2015[
    december_2015["provider_code"] == "RGT"
].copy()

december_2015["reporting_month"] = "2015-12-01"

# Read January 2016 provider data
january_2016 = pd.read_excel(
    DATA_PATH / "January-2016-AE-by-provider-3rN3I.xls",
    sheet_name="A&E Data",
    header=15
)

january_2016 = january_2016.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

january_2016 = january_2016[
    january_2016["provider_code"] == "RGT"
].copy()

january_2016["reporting_month"] = "2016-01-01"


# Read February 2016 provider data
february_2016 = pd.read_excel(
    DATA_PATH / "February-2016-AE-by-provider-1gWNy-Revised-11082016.xls",
    sheet_name="A&E Data",
    header=15
)

february_2016 = february_2016.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

february_2016 = february_2016[
    february_2016["provider_code"] == "RGT"
].copy()

february_2016["reporting_month"] = "2016-02-01"


# Read March 2016 provider data
march_2016 = pd.read_excel(
    DATA_PATH / "March-2016-AE-by-provider-9g0dQ-Revised-11082016.xls",
    sheet_name="A&E Data",
    header=15
)

march_2016 = march_2016.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

march_2016 = march_2016[
    march_2016["provider_code"] == "RGT"
].copy()

march_2016["reporting_month"] = "2016-03-01"

# 2. Read March 2019
march = pd.read_csv(DATA_PATH / "March_2019_provider_data.csv")

march = march.rename(columns={
    "Org Code": "provider_code",
    "Org name": "provider_name",
    "Number of A&E attendances Type 1": "type1_attendances",
    "Number of A&E attendances Type 2": "type2_attendances",
    "Number of A&E attendances Other A&E Department": "type3_attendances",
    "Emergency admissions via A&E - Type 1": "emergency_admissions_via_ae"
})

march["total_attendances"] = (
    march["type1_attendances"]
    + march["type2_attendances"]
    + march["type3_attendances"]
)

march["reporting_month"] = "2019-03-01"


# 3. Read April–August 2019 monthly provider CSV files

monthly_files = [
    "April_2019.csv",
    "May_2019.csv",
    "June_2019.csv",
    "July_2019.csv",
    "August_2019.csv",
    "September_2019.csv",
    "October_2019.csv",
    "November_2019.csv",
    "December_2019.csv",
    "January_2020.csv",
    "February_2020.csv",
    "March_2020.csv"
]

monthly_data = []

for filename in monthly_files:

    # Read CSV, handling UTF-8 BOM if present
    df = pd.read_csv(DATA_PATH / filename, encoding="utf-8-sig")

    # Rename source columns to our standard schema
    df = df.rename(columns={
        "Org Code": "provider_code",
        "Org name": "provider_name",
        "Number of A&E attendances Type 1": "type1_attendances",
        "Number of A&E attendances Type 2": "type2_attendances",
        "Number of A&E attendances Other A&E Department": "type3_attendances",
        "Emergency admissions via A&E - Type 1": "emergency_admissions_via_ae"
    })

    # Keep Cambridge University Hospitals only
    df = df[
        df["provider_code"] == "RGT"
    ].copy()

    # Calculate total attendances across all three department types
    df["total_attendances"] = (
        df["type1_attendances"]
        + df["type2_attendances"]
        + df["type3_attendances"]
    )

    # Extract reporting month from the source Period field
    df["reporting_month"] = (
        pd.to_datetime(
            df["Period"].str.replace("MSitAE-", "", regex=False),
            format="%B-%Y"
        )
        .dt.strftime("%Y-%m-%d")
    )

    # Keep only the eight standard columns
    df = df[[
        "provider_code",
        "provider_name",
        "type1_attendances",
        "type2_attendances",
        "type3_attendances",
        "total_attendances",
        "emergency_admissions_via_ae",
        "reporting_month"
    ]]

    monthly_data.append(df)

# Combine all five monthly files
april_to_august = pd.concat(monthly_data, ignore_index=True)

# 4. Read April 2020–March 2021 monthly provider CSV files

monthly_files_2020_2021 = [
    "April_2020.csv",
    "May_2020.csv",
    "June_2020.csv",
    "July_2020.csv",
    "August_2020.csv",
    "September_2020.csv",
    "October_2020.csv",
    "November_2020.csv",
    "December_2020.csv",
    "January_2021.csv",
    "February_2021.csv",
    "March_2021.csv"
]

monthly_data_2020_2021 = []

for filename in monthly_files_2020_2021:

    # Read the monthly CSV
    df = pd.read_csv(DATA_PATH / filename, encoding="utf-8-sig")

    # Rename ordinary attendance columns to the standard schema
    df = df.rename(columns={
        "Org Code": "provider_code",
        "Org name": "provider_name",
        "A&E attendances Type 1": "type1_attendances",
        "A&E attendances Type 2": "type2_attendances",
        "A&E attendances Other A&E Department": "type3_attendances",
        "Emergency admissions via A&E - Type 1": "emergency_admissions_via_ae"
    })

    # Keep Cambridge University Hospitals only
    df = df[df["provider_code"] == "RGT"].copy()

    # Calculate total ordinary attendances (excluding booked appointments)
    df["total_attendances"] = (
        df["type1_attendances"]
        + df["type2_attendances"]
        + df["type3_attendances"]
    )

    # Convert source reporting period into a standard date
    df["reporting_month"] = (
        pd.to_datetime(
            df["Period"].str.replace("MSitAE-", "", regex=False),
            format="%B-%Y"
        )
        .dt.strftime("%Y-%m-%d")
    )

    # Keep only the eight standard columns
    df = df[[
        "provider_code",
        "provider_name",
        "type1_attendances",
        "type2_attendances",
        "type3_attendances",
        "total_attendances",
        "emergency_admissions_via_ae",
        "reporting_month"
    ]]

    monthly_data_2020_2021.append(df)

# Combine all 12 monthly files
april_2020_to_march_2021 = pd.concat(
    monthly_data_2020_2021,
    ignore_index=True
)
# 5. Read April 2021–March 2022 monthly provider CSV files

monthly_files_2021_2022 = [
    "April_2021.csv",
    "May_2021.csv",
    "June_2021.csv",
    "July_2021.csv",
    "August_2021.csv",
    "September_2021.csv",
    "October_2021.csv",
    "November_2021.csv",
    "December_2021.csv",
    "January_2022.csv",
    "February_2022.csv",
    "March_2022.csv"
]

monthly_data_2021_2022 = []

for filename in monthly_files_2021_2022:
    df = pd.read_csv(DATA_PATH / filename, encoding="utf-8-sig")

    df = df.rename(columns={
        "Org Code": "provider_code",
        "Org name": "provider_name",
        "A&E attendances Type 1": "type1_attendances",
        "A&E attendances Type 2": "type2_attendances",
        "A&E attendances Other A&E Department": "type3_attendances",
        "Emergency admissions via A&E - Type 1": "emergency_admissions_via_ae"
    })

    df = df[df["provider_code"] == "RGT"].copy()

    df["total_attendances"] = (
        df["type1_attendances"]
        + df["type2_attendances"]
        + df["type3_attendances"]
    )

    df["reporting_month"] = (
        pd.to_datetime(
            df["Period"].str.replace("MSitAE-", "", regex=False),
            format="%B-%Y"
        ).dt.strftime("%Y-%m-%d")
    )

    df = df[[
        "provider_code",
        "provider_name",
        "type1_attendances",
        "type2_attendances",
        "type3_attendances",
        "total_attendances",
        "emergency_admissions_via_ae",
        "reporting_month"
    ]]

    monthly_data_2021_2022.append(df)

april_2021_to_march_2022 = pd.concat(
    monthly_data_2021_2022,
    ignore_index=True
)


# ============================================================
# APRIL 2022 TO NOVEMBER 2026 — MONTHLY CSV STANDARDISATION
# ============================================================

import calendar

# Generate all required monthly file names
forecast_months = pd.date_range(
    start="2022-04-01",
    end="2026-11-01",
    freq="MS"
)

new_monthly_records = []

for month in forecast_months:

    filename = f"{month.strftime('%B')}_{month.year}.csv"

    file_path = DATA_PATH / filename

    # Read the monthly NHS England CSV
    df = pd.read_csv(file_path, encoding="utf-8-sig")

    # Keep only Cambridge University Hospitals (RGT)
    rgt = df[
        df["Org Code"].astype(str).str.strip() == "RGT"
    ].copy()

    # Confirm exactly one RGT record exists
    if len(rgt) != 1:
        raise ValueError(
            f"{filename}: Expected 1 RGT record, found {len(rgt)}"
        )

    # Convert attendance columns to numeric values
    type1 = pd.to_numeric(
        rgt["A&E attendances Type 1"].iloc[0],
        errors="coerce"
    )

    type2 = pd.to_numeric(
        rgt["A&E attendances Type 2"].iloc[0],
        errors="coerce"
    )

    type3 = pd.to_numeric(
        rgt["A&E attendances Other A&E Department"].iloc[0],
        errors="coerce"
    )

    # Do not silently accept missing attendance values
    if pd.isna(type1) or pd.isna(type2) or pd.isna(type3):
        raise ValueError(f"{filename}: Missing attendance value for RGT")

    # Standardise the record
    new_monthly_records.append({
        "provider_code": "RGT",
        "provider_name": rgt["Org name"].iloc[0],
        "type1_attendances": type1,
        "type2_attendances": type2,
        "type3_attendances": type3,
        "total_attendances": type1 + type2 + type3,
        "emergency_admissions_via_ae": pd.to_numeric(
            rgt["Emergency admissions via A&E - Type 1"].iloc[0],
            errors="coerce"
        ),
        "reporting_month": month
    })

# Convert the records into a DataFrame
april_2022_to_november_2026 = pd.DataFrame(new_monthly_records)

print("\nApril 2022 to November 2026 standardisation completed.")
print("New monthly records:", len(april_2022_to_november_2026))



# 3. Read November 2026
november = pd.read_excel(
    DATA_PATH / "November-26-AE-by-provider-Lx3n7.xls",
    sheet_name="Provider Level Data",
    engine="xlrd",
    header=15
)

november = november.rename(columns={
    "Code": "provider_code",
    "Name": "provider_name",
    "Type 1 Departments - Major A&E": "type1_attendances",
    "Type 2 Departments - Single Specialty": "type2_attendances",
    "Type 3 Departments - Other A&E/Minor Injury Unit": "type3_attendances",
    "Total attendances": "total_attendances",
    "Total Emergency Admissions via A&E": "emergency_admissions_via_ae"
})

november["reporting_month"] = "2026-11-01"


# 4. Define common columns
columns = [
    "provider_code",
    "provider_name",
    "type1_attendances",
    "type2_attendances",
    "type3_attendances",
    "total_attendances",
    "emergency_admissions_via_ae",
    "reporting_month"
]

# 5. Keep only RGT records from each source
june = june[june["provider_code"] == "RGT"][columns]
march = march[march["provider_code"] == "RGT"][columns]
november = november[november["provider_code"] == "RGT"][columns]

# 6. Combine all three datasets
# Define the common dataset structure
standard_columns = [
    "provider_code",
    "provider_name",
    "type1_attendances",
    "type2_attendances",
    "type3_attendances",
    "total_attendances",
    "emergency_admissions_via_ae",
    "reporting_month"
]

# Select the same columns from every monthly dataset
june = june[standard_columns]
july = july[standard_columns]
march = march[standard_columns]
november = november[standard_columns]
august = august[standard_columns]
september = september[standard_columns]
october = october[standard_columns]
november_2015 = november_2015[standard_columns]
december_2015 = december_2015[standard_columns]
january_2016 = january_2016[standard_columns]
february_2016 = february_2016[standard_columns]
march_2016 = march_2016[standard_columns]
april_to_august = april_to_august[standard_columns]
april_2020_to_march_2021 = april_2020_to_march_2021[standard_columns]
april_2021_to_march_2022 = april_2021_to_march_2022[standard_columns]
april_2020_to_march_2021 = april_2020_to_march_2021[standard_columns]
april_2022_to_november_2026 = april_2022_to_november_2026[standard_columns]

# Combine monthly datasets
combined = pd.concat([
    june,
    july,
    august,
    september,
    october,
    november_2015,
    december_2015,
    january_2016,
    february_2016,
    march_2016,
    march,
    april_to_august,
    april_2020_to_march_2021,
    april_2021_to_march_2022,
    april_2022_to_november_2026
], ignore_index=True)


# Standardise provider name across all records
combined["provider_name"] = "Cambridge University Hospitals NHS Foundation Trust"


# 7. Sort chronologically
combined["reporting_month"] = pd.to_datetime(combined["reporting_month"])
combined = combined.sort_values("reporting_month")

print("Combined dataset:")
print(combined.to_string(index=False))

print("\nDataset shape:", combined.shape)

print("\nUnique provider names:")
print(combined["provider_name"].unique())

print("\nUnique provider codes:")
print(combined["provider_code"].unique())

# Create processed data folder
OUTPUT_PATH = Path("../Data/Processed")
OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

# Save combined dataset
combined.to_csv(
    OUTPUT_PATH / "nhs_rgt_attendance_test.csv",
    index=False
)

print("\nDataset saved successfully!")


