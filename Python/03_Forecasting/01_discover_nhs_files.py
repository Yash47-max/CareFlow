from pathlib import Path
import pandas as pd

# Locate September 2015 workbook
FILE_PATH = Path(
    "../Data/Raw/NHS_England_AE/December-2015-AE-by-provider-bo8U1-1.xls"
)

# Read the A&E Data sheet
df = pd.read_excel(
    FILE_PATH,
    sheet_name="A&E Data",
    header=15
)

# Display dataset information
print("Shape:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

# Display Cambridge University Hospitals record
print("\nRGT provider record:")
print(
    df[df["Code"] == "RGT"]
    .T
    .to_string()
)



