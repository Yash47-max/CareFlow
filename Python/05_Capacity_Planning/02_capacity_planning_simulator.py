
import pandas as pd
from pathlib import Path

# Locate project folders
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data" / "Processed"

# Load the historical weighted hourly demand profile
demand_df = pd.read_csv(
    DATA_FOLDER / "careflow_hourly_demand_profile.csv"
)

# Define hypothetical scenario assumptions
DAILY_DEMAND = 200
PATIENTS_PER_STAFF_PER_HOUR = 2

# Estimate hourly demand from the historical demand distribution
demand_df["hourly_demand"] = (
    DAILY_DEMAND * demand_df["demand_share_pct"] / 100
)

# Define hypothetical baseline staffing
demand_df["baseline_staff"] = 5

# Define alternative staffing: 7 staff during peak hours
demand_df["alternative_staff"] = demand_df["ARRIVAL_HOUR"].apply(
    lambda hour: 7 if 10 <= hour <= 19 else 5
)

# Calculate hourly capacity for both scenarios
demand_df["baseline_capacity"] = (
    demand_df["baseline_staff"] * PATIENTS_PER_STAFF_PER_HOUR
)

demand_df["alternative_capacity"] = (
    demand_df["alternative_staff"] * PATIENTS_PER_STAFF_PER_HOUR
)

# Calculate capacity gaps: negative means a shortfall
demand_df["baseline_gap"] = (
    demand_df["baseline_capacity"] - demand_df["hourly_demand"]
)

demand_df["alternative_gap"] = (
    demand_df["alternative_capacity"] - demand_df["hourly_demand"]
)

# Identify hours with simulated capacity shortfalls
demand_df["baseline_shortfall"] = demand_df["baseline_gap"] < 0
demand_df["alternative_shortfall"] = demand_df["alternative_gap"] < 0

# Display scenario results
columns_to_display = [
    "ARRIVAL_HOUR",
    "hourly_demand",
    "baseline_staff",
    "baseline_capacity",
    "baseline_gap",
    "alternative_staff",
    "alternative_capacity",
    "alternative_gap"
]

print("\n--- HOURLY CAPACITY SIMULATION ---")
print(demand_df[columns_to_display].round(2).to_string(index=False))

# Summarise each scenario
print("\n--- SCENARIO SUMMARY ---")

for scenario in ["baseline", "alternative"]:
    shortfall_hours = demand_df[f"{scenario}_shortfall"].sum()
    total_capacity = demand_df[f"{scenario}_capacity"].sum()

    print(f"\n{scenario.upper()} SCENARIO")
    print("Total simulated daily demand:", round(demand_df["hourly_demand"].sum(), 2))
    print("Total theoretical daily capacity:", round(total_capacity, 2))
    print("Hours with capacity shortfall:", int(shortfall_hours))

# Compare the reduction in shortfall hours
baseline_shortfalls = demand_df["baseline_shortfall"].sum()
alternative_shortfalls = demand_df["alternative_shortfall"].sum()

if baseline_shortfalls > 0:
    reduction_pct = (
        (baseline_shortfalls - alternative_shortfalls)
        / baseline_shortfalls
    ) * 100
else:
    reduction_pct = 0

print("\n--- SCENARIO COMPARISON ---")
print(f"Shortfall hour reduction: {reduction_pct:.2f}%")

# Save simulation output
output_path = DATA_FOLDER / "careflow_capacity_simulation.csv"
demand_df.to_csv(output_path, index=False)

print("\nSaved to:", output_path)
