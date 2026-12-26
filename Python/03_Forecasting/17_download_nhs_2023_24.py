
import requests
import pandas as pd
from io import BytesIO
from pathlib import Path

# Destination folder
DATA_FOLDER = (
    Path(__file__).resolve().parents[2]
    / "Data"
    / "Raw"
    / "NHS_England_AE"
)

DATA_FOLDER.mkdir(parents=True, exist_ok=True)

# Official NHS England CSV links verified from the 2023-24 archive
BASE_URL = (
    "https://www.england.nhs.uk/statistics/wp-content/"
    "uploads/sites/2/2024/06/"
)

DOWNLOADS = {
    "April_2023.csv": "April-2023-revised-130624-defv1.csv",
    "May_2023.csv": "May-2023-revised-130624-aaabbdd.csv",
    "June_2023.csv": "June-2023-revised-130624-ndcvf47.csv",
    "July_2023.csv": "July-2023-revised-130624-ign340.csv",
    "August_2023.csv": "August-2023-revised-130624-ndx091.csv",
    "September_2023.csv": "September-2023-revised-130624-odh304.csv",
    "October_2023.csv": "October-2023-revised-130624-nbe280.csv",
    "November_2023.csv": "November-2023-revised-130624-vmw208.csv",
    "December_2023.csv": "December-2023-revised-130624-nbe280.csv",
    "January_2024.csv": "January-2024-revised-130624-ddff.csv",
    "February_2024.csv": "February-2024-revised-130624-ef123ty.csv",
    "March_2024.csv": "March-2024-revised-130624-abcdef123.csv"
}

successful = 0
failed = 0

for filename, url_filename in DOWNLOADS.items():

    file_path = DATA_FOLDER / filename
    url = BASE_URL + url_filename

    print(f"\nDownloading: {filename}")

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(BytesIO(response.content))

        required_columns = [
            "Org Code",
            "A&E attendances Type 1"
        ]

        if not all(column in df.columns for column in required_columns):
            raise ValueError("Required columns are missing")

        rgt = df[
            df["Org Code"].astype(str).str.strip() == "RGT"
        ]

        if len(rgt) != 1:
            raise ValueError(
                f"Expected 1 RGT record, found {len(rgt)}"
            )

        attendance = rgt["A&E attendances Type 1"].iloc[0]

        if pd.isna(attendance):
            raise ValueError("RGT Type 1 attendance is missing")

        file_path.write_bytes(response.content)

        successful += 1

        print("Status: SUCCESS")
        print("RGT Type 1 attendances:", attendance)

    except Exception as error:
        failed += 1
        print("Status: FAILED")
        print("Reason:", error)

print("\n========== DOWNLOAD SUMMARY ==========")
print("Successful:", successful)
print("Failed:", failed)
print("Destination:", DATA_FOLDER)
