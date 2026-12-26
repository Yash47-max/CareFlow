
from pathlib import Path
import pandas as pd

# Locate the folder containing the downloaded NHS files
DATA_FOLDER = (
    Path(__file__).resolve().parents[2]
    / "Data"
    / "Raw"
    / "NHS_England_AE"
)

# The five monthly files we want to inspect
FILES = [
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
    "March_2020.csv",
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
    "March_2021.csv",
]

# Column containing Type 1 A&E attendance counts
TYPE1_COLUMN = "Number of A&E attendances Type 1"

for filename in FILES:
    file_path = DATA_FOLDER / filename

    print("\n" + "=" * 65)
    print(f"FILE: {filename}")
    print("=" * 65)

    # Check that the file exists
    if not file_path.exists():
        print("ERROR: File not found")
        continue

    # utf-8-sig handles CSV files with or without a UTF-8 BOM
    df = pd.read_csv(file_path, encoding="utf-8-sig")
    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes.to_string())

    # Display the file dimensions
    print("Shape:", df.shape)

    # Check that the required columns are present
    required_columns = [
    "Period",
    "Org Code",
    "Org name",
]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        continue

    
    # Find Cambridge University Hospitals (provider code RGT)
    rgt = df[df["Org Code"].astype(str).str.strip() == "RGT"]

    print("\nRGT attendance details:")

    # Find ordinary Type 1 attendance columns
    attendance_columns = [
        col for col in df.columns
        if "attendances Type 1" in col
    ]

    # Find separately reported booked Type 1 appointments
    booked_columns = [
        col for col in df.columns
        if "Booked Appointments Type 1" in col
    ]

    print("RGT records found:", len(rgt))

    if rgt.empty:
        print("WARNING: RGT not found in this file")
        continue

    # Display ordinary and booked Type 1 attendance counts
    display_columns = [
        "Period", "Org Code", "Org name"
    ] + attendance_columns + booked_columns

    print(
        rgt[display_columns].to_string(index=False)
    )

print("\nInspection completed.")
