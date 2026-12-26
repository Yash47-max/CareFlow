
import requests
import pandas as pd
from pathlib import Path

# Store downloaded files in the existing NHS raw-data folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data" / "Raw" / "NHS_England_AE"
DATA_FOLDER.mkdir(parents=True, exist_ok=True)

# Official NHS England monthly CSV links (latest versions listed)
FILES = {
    "April_2024": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2024/11/Monthly-AE-April-2024-revised.csv",
    "May_2024": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2024/06/Monthly-AE-May-2024.csv",
    "June_2024": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2024/07/Monthly-AE-June-2024.csv",
    "July_2024": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2024/11/Monthly-AE-July-2024-revised.csv",
    "August_2024": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2024/09/Monthly-AE-August-2024.csv",
    "September_2024": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2024/10/Monthly-AE-September-2024.csv",
    "October_2024": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/05/Monthly-AE-October-2024-revised.csv",
    "November_2024": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/05/Monthly-AE-November-2024-revised.csv",
    "December_2024": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/01/Monthly-AE-December-2024.csv",
    "January_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/02/Monthly-AE-January-2025.csv",
    "February_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/05/Monthly-AE-February-2025-revised.csv",
    "March_2025": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2025/04/Monthly-AE-March-2025.csv",
}

# Possible Type 1 column names used in NHS England files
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

        # Read the downloaded CSV
        from io import BytesIO
        df = pd.read_csv(BytesIO(response.content), encoding="utf-8-sig")

        # Identify required columns
        code_col = "Org Code"
        type1_col = next(
            (col for col in TYPE1_COLUMNS if col in df.columns),
            None
        )

        if code_col not in df.columns:
            raise ValueError("Org Code column not found")

        if type1_col is None:
            raise ValueError(
                f"Type 1 column not found. Available columns: {list(df.columns)}"
            )

        # Check Cambridge University Hospitals (RGT)
        rgt = df[df[code_col].astype(str).str.strip() == "RGT"]

        if len(rgt) != 1:
            raise ValueError(f"Expected 1 RGT record, found {len(rgt)}")

        if pd.isna(rgt.iloc[0][type1_col]):
            raise ValueError("RGT Type 1 attendance value is missing")

        # Save the original CSV
        output_path = DATA_FOLDER / f"{month}.csv"
        output_path.write_bytes(response.content)

        print(f"HTTP Status: {response.status_code}")
        print(f"File size: {len(response.content):,} bytes")
        print(f"RGT Type 1 attendances: {rgt.iloc[0][type1_col]}")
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
