
import requests
import pandas as pd
from pathlib import Path
from io import BytesIO

# Store files in the existing NHS raw-data folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data" / "Raw" / "NHS_England_AE"
DATA_FOLDER.mkdir(parents=True, exist_ok=True)

# Official NHS England CSV links using the latest versions supplied
FILES = {
    "April_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/11/April-2025-CSV-revised.csv",
    "May_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/11/May-2025-CSV-revised.csv",
    "June_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/11/June-2025-CSV-revised.csv",
    "July_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/11/July-2025-CSV-revised.csv",
    "August_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/11/August-2025-CSV-revised.csv",
    "September_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/11/September-2025-CSV-revised.csv",
    "October_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/05/Monthly-AE-October-2025-revised-fly02sk.csv",
    "November_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/05/Monthly-AE-Nov-25-CSV-revised.csv",
    "December_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/05/Monthly-AE-December-2025-revised-g9Hy6.csv",
    "January_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/05/Monthly-AE-January-2026-revised-3dker.csv",
    "February_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/03/February-2026-CSV-Dl8t54.csv",
    "March_2026": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/05/Monthly-AE-March-2026-revised-flkg42.csv",
}

# Possible Type 1 column names across NHS England publications
TYPE1_COLUMNS = [
    "A&E attendances Type 1",
    "Number of A&E attendances Type 1",
]

successful = 0
failed = 0

for month, url in FILES.items():
    print("\n" + "=" * 65)
    print(f"Downloading: {month}")

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        # Read CSV directly from the downloaded response
        df = pd.read_csv(
            BytesIO(response.content),
            encoding="utf-8-sig"
        )

        # Find the required provider and Type 1 columns
        code_col = "Org Code"
        type1_col = next(
            (col for col in TYPE1_COLUMNS if col in df.columns),
            None
        )

        if code_col not in df.columns:
            raise ValueError("Org Code column not found")

        if type1_col is None:
            raise ValueError(
                f"Type 1 column not found. Columns: {list(df.columns)}"
            )

        # Select Cambridge University Hospitals (RGT)
        rgt = df[
            df[code_col].astype(str).str.strip() == "RGT"
        ]

        if len(rgt) != 1:
            raise ValueError(
                f"Expected exactly 1 RGT record, found {len(rgt)}"
            )

        # Validate the Type 1 attendance value
        type1_value = rgt.iloc[0][type1_col]

        if pd.isna(type1_value):
            raise ValueError("RGT Type 1 attendance value is missing")

        # Save the original CSV without changing its contents
        output_path = DATA_FOLDER / f"{month}.csv"
        output_path.write_bytes(response.content)

        print(f"HTTP Status: {response.status_code}")
        print(f"File size: {len(response.content):,} bytes")
        print(f"RGT Type 1 attendances: {type1_value}")
        print(f"Saved: {output_path.name}")
        print("Validation: PASSED")

        successful += 1

    except Exception as error:
        print(f"FAILED: {error}")
        failed += 1

print("\n" + "=" * 65)
print("DOWNLOAD SUMMARY")
print("=" * 65)
print(f"Successful: {successful}/12")
print(f"Failed: {failed}/12")
print(f"Destination: {DATA_FOLDER}")
