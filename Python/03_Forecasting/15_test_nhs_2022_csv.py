import requests
import pandas as pd
from io import BytesIO

url = "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2024/06/April-2022-revised-130624-F4scP.csv"

response = requests.get(url, timeout=30)

print("Status:", response.status_code)
print("File size:", len(response.content), "bytes")

response.raise_for_status()

df = pd.read_csv(BytesIO(response.content))

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nRGT provider record:")

rgt = df[df["Org Code"] == "RGT"]

print(
    rgt[
        [
            "Org Code",
            "Org name",
            "A&E attendances Type 1"
        ]
    ].to_string(index=False)
)