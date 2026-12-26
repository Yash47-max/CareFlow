from pathlib import Path
import pyreadr

# Locate the downloaded R dataset
FILE_PATH = (
    Path(__file__).resolve().parents[2]
    / "Data" / "Raw" / "NHS_England_AE"
    / "ae_attendances.rda"
)

# Read the R data file
result = pyreadr.read_r(str(FILE_PATH))

# Show available datasets inside the file
print("Objects found:", list(result.keys()))

# Inspect the first dataset
df = next(iter(result.values()))

print("\nDataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head().to_string(index=False))

print("\nDate range:")
print(df["period"].min(), "to", df["period"].max())

print("\nProvider code RGT:")
print(df[df["org_code"] == "RGT"].head(10).to_string(index=False))

# Filter Cambridge University Hospitals Type 1 records
rgt_type1 = df[
    (df["org_code"] == "RGT") &
    (df["type"] == "1")
].copy()

# Sort records by month
rgt_type1 = rgt_type1.sort_values("period")

# Display monthly coverage
print("\nRGT Type 1 monthly coverage:")
print(rgt_type1[["period", "attendances"]].to_string(index=False))

# Check expected number of months and duplicate months
print("\nTotal Type 1 records:", len(rgt_type1))
print("Unique months:", rgt_type1["period"].nunique())
print("Duplicate months:", rgt_type1["period"].duplicated().sum())