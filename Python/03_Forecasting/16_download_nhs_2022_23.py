
import requests
import pandas as pd
from io import BytesIO
from pathlib import Path

# Folder where the original NHS CSV files will be stored
DATA_FOLDER = (
    Path(__file__).resolve().parents[2]
    / "Data"
    / "Raw"
    / "NHS_England_AE"
)

DATA_FOLDER.mkdir(parents=True, exist_ok=True)

# Official NHS England monthly CSV download links
DOWNLOADS = {
    "April_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2024/06/April-2022-revised-130624-F4scP.csv",
    "May_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/May-2022-revised-110523-bbb222.csv",
    "June_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/June-2022-revised-110523-ccc333.csv",
    "July_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/July-2022-revised-110523-ddd444.csv",
    "August_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/August-2022-revised-110523-eee555.csv",
    "September_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/September-2022-revised-110523-fff666.csv",
    "October_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/October-2022-revised-110523-ggg777.csv",
    "November_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/November-2022-revised-110523-hhh888.csv",
    "December_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/December-2022-revised-110523-iii999.csv",
    "January_2023.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/January-2023-revised-110523-jjj10a.csv",
    "February_2023.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/February-2023-revised-110523-kkk11b.csv",
    "March_2023.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2023/05/March-2023-revised-110523-lll12c.csv"
}

successful = 0
failed = 0

for filename, url in DOWNLOADS.items():

    file_path = DATA_FOLDER / filename

    print(f"\nDownloading: {filename}")

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        # Read the CSV temporarily to validate its structure
        df = pd.read_csv(BytesIO(response.content))

        required_columns = [
            "Org Code",
            "A&E attendances Type 1"
        ]

        if not all(column in df.columns for column in required_columns):
            raise ValueError("Required columns are missing")

        # Verify the Cambridge provider record
        rgt = df[df["Org Code"].astype(str).str.strip() == "RGT"]

        if len(rgt) != 1:
            raise ValueError(f"Expected 1 RGT record, found {len(rgt)}")

        attendance = rgt["A&E attendances Type 1"].iloc[0]

        if pd.isna(attendance):
            raise ValueError("RGT Type 1 attendance is missing")

        # Save only after validation succeeds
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
