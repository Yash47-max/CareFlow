
import pandas as pd
from pathlib import Path

# Locate the CareFlow project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define input and output paths
INPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "careflow_curated.csv"
OUTPUT_FOLDER = PROJECT_ROOT / "Data" / "Processed"

# Load the curated ED dataset
df = pd.read_csv(INPUT_FILE)

# Calculate the IQR threshold using valid waiting times
q1 = df["WAITTIME"].quantile(0.25)
q3 = df["WAITTIME"].quantile(0.75)
iqr = q3 - q1
upper_limit = q3 + (1.5 * iqr)

# Flag records with unusually long waiting times
df["ANOMALY"] = (
    df["WAITTIME"].notna() &
    (df["WAITTIME"] > upper_limit)
)

# Extract flagged records only
anomalies = df[df["ANOMALY"]].copy()

# Create triage-wise anomaly summary
summary = (
    df[df["WAITTIME"].notna()]
    .groupby("TRIAGE_CATEGORY")
    .agg(
        total_records=("WAITTIME", "size"),
        flagged_records=("ANOMALY", "sum"),
        average_wait=("WAITTIME", "mean")
    )
    .reset_index()
)

# Calculate flagged percentage for each category
summary["flagged_percent"] = (
    summary["flagged_records"] /
    summary["total_records"] * 100
).round(2)

# Save both output files
anomalies.to_csv(
    OUTPUT_FOLDER / "careflow_wait_time_anomalies.csv",
    index=False
)

summary.to_csv(
    OUTPUT_FOLDER / "careflow_anomaly_triage_summary.csv",
    index=False
)

# Display results
print("\n--- WAIT TIME ANOMALY DETECTION ---")
print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Upper threshold:", upper_limit)
print("Valid records:", df["WAITTIME"].notna().sum())
print("Flagged records:", len(anomalies))
print("Flagged percentage:", round(len(anomalies) / df["WAITTIME"].notna().sum() * 100, 2), "%")

print("\n--- TRIAGE-WISE SUMMARY ---")
print(summary.sort_values("flagged_percent", ascending=False).to_string(index=False))

print("\nOutput files saved successfully.")
