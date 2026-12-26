from pathlib import Path
import pandas as pd

DATA_FOLDER = Path(__file__).resolve().parents[2] / "Data" / "Raw" / "NHS_England_AE"

FILES = [
    "January-2016-AE-by-provider-3rN3I.xls",
    "February-2016-AE-by-provider-1gWNy-Revised-11082016.xls",
    "March-2016-AE-by-provider-9g0dQ-Revised-11082016.xls"
]

for filename in FILES:
    file_path = DATA_FOLDER / filename

    print(f"\n{'=' * 50}")
    print("FILE:", filename)

    try:
        df = pd.read_excel(file_path, sheet_name="A&E Data", header=15)

        print("Shape:", df.shape)
        print("Columns:", df.columns.tolist())

        rgt = df[df["Code"] == "RGT"]

        if not rgt.empty:
            print("\nCambridge (RGT) record:")
            print(rgt.to_string(index=False))
        else:
            print("\nRGT provider not found.")

    except Exception as error:
        print("Verification failed:", error)