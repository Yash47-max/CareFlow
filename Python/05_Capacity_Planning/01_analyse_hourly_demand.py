
import pandas as pd
from pathlib import Path

# Locate the project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Read the curated ED dataset
data_path = PROJECT_ROOT / "Data" / "Processed" / "careflow_curated.csv"
df = pd.read_csv(data_path)

# Keep records with a valid arrival hour and survey weight
valid_df = df.dropna(subset=["ARRIVAL_HOUR", "PATWT"]).copy()

# Calculate raw record counts and weighted estimated visits by hour
hourly_profile = (
    valid_df.groupby("ARRIVAL_HOUR")
    .agg(
        sample_records=("PATWT", "size"),
        weighted_visits=("PATWT", "sum")
    )
    .reset_index()
    .sort_values("ARRIVAL_HOUR")
)

# Calculate each hour's percentage of total weighted visits
total_weighted_visits = hourly_profile["weighted_visits"].sum()

hourly_profile["demand_share_pct"] = (
    hourly_profile["weighted_visits"] / total_weighted_visits * 100
)

# Display the hourly demand profile
print("\n--- WEIGHTED HOURLY DEMAND PROFILE ---")
print(hourly_profile.round(2).to_string(index=False))

# Display totals for verification
print("\nTotal valid records:", len(valid_df))
print("Total weighted visits:", round(total_weighted_visits, 2))
print("Total demand share:", round(hourly_profile["demand_share_pct"].sum(), 2), "%")

# Save the result
output_path = PROJECT_ROOT / "Data" / "Processed" / "careflow_hourly_demand_profile.csv"
hourly_profile.to_csv(output_path, index=False)

print("\nSaved to:", output_path)


