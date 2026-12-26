
import requests
import pandas as pd
from pathlib import Path
from io import BytesIO

# Project folders
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data" / "Raw" / "NHS_England_AE"
DATA_FOLDER.mkdir(parents=True, exist_ok=True)

# Official revised NHS England CSV files
files = {
    "April_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/11/April-2026-Revised-12.11.26-CSV-28KB-aW27FD.csv",
    "May_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/11/May-2026-Revised-12.11.26-CSV-28KB-Ea65dF.csv",
    "June_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/11/June-2026-Revised-12.11.26-CSV-28KB-Re79AS.csv",
    "July_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/11/July-2026-Revised-12.11.26-CSV-28KB-ws81YT.csv",
    "August_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/11/August-2026-Revised-12.11.26-CSV-28KB-Pq49Sq.csv",
    "September_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/10/September-2026-CSV-Re72Eh.csv",
    "October_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/11/October-2026-CSV-WD35qg.csv",
    "November_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/12/November-2026-CSV-Y76asW.csv"
}

successful = 0
failed = 0

for month, url in files.items():

    print("\n" + "=" * 65)
    print(f"Downloading: {month}")
    print("=" * 65)

    try:
        response = requests.get(url, timeout=60)
        print("HTTP Status:", response.status_code)

        response.raise_for_status()

        print("File size:", f"{len(response.content):,} bytes")

        df = pd.read_csv(BytesIO(response.content))

        # Identify the Type 1 attendance column
        type1_columns = [
            "A&E attendances Type 1",
            "Number of A&E attendances Type 1"
        ]

        type1_column = next(
            (col for col in type1_columns if col in df.columns),
            None
        )

        if "Org Code" not in df.columns or type1_column is None:
            raise ValueError("Required provider or Type 1 column missing.")

        # Find Cambridge University Hospitals (RGT)
        rgt = df[df["Org Code"].astype(str).str.strip() == "RGT"]

        if len(rgt) != 1:
            raise ValueError(f"Expected 1 RGT record, found {len(rgt)}.")

        value = rgt[type1_column].iloc[0]

        if pd.isna(value):
            raise ValueError("RGT Type 1 attendance is missing.")

        # Save only after validation
        output_file = DATA_FOLDER / f"{month}.csv"
        df.to_csv(output_file, index=False)

        print("RGT Type 1 attendances:", value)
        print("Saved:", output_file.name)
        print("Validation: PASSED")

        successful += 1

    except Exception as error:
        print("ERROR:", error)
        failed += 1

print("\n" + "=" * 65)
print("DOWNLOAD SUMMARY")
print("=" * 65)
print(f"Successful: {successful}/{len(files)}")
print(f"Failed: {failed}/{len(files)}")
print("Destination:", DATA_FOLDER)
