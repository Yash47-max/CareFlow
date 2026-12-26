
import pandas as pd
from pathlib import Path

DATA_PATH = Path("../Data/Raw/NHS_England_AE")

sample_files = [
    "April_2022.csv",
    "April_2023.csv",
    "April_2024.csv",
    "April_2025.csv",
    "April_2026.csv",
    "November_2026.csv"
]

for filename in sample_files:

    print("\n" + "=" * 65)
    print("FILE:", filename)
    print("=" * 65)

    # Read the complete CSV file
    df = pd.read_csv(
        DATA_PATH / filename,
        encoding="utf-8-sig"
    )

    print("\nColumns:")
    for column in df.columns:
        print("-", column)

    # Find the RGT provider
    rgt_data = df[
        df["Org Code"].astype(str).str.strip() == "RGT"
    ]

    print("\nRGT sample:")
    print(rgt_data.to_string(index=False))
