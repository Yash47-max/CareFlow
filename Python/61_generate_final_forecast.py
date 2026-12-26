
import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# Make the separately installed Statsmodels package available
sys.path.insert(0, r"E:\CareFlow_Python_Packages")

from statsmodels.tsa.holtwinters import ExponentialSmoothing


# Locate the CareFlow project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Define input and output paths
INPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_type1_forecasting_series.csv"
OUTPUT_FILE = PROJECT_ROOT / "Data" / "Processed" / "nhs_rgt_final_forecast.csv"
CHART_FOLDER = PROJECT_ROOT / "Data" / "Processed" / "Forecast_Charts"

CHART_FOLDER.mkdir(parents=True, exist_ok=True)


# Load and prepare monthly Type 1 attendance data
df = pd.read_csv(INPUT_FILE, parse_dates=["reporting_month"])
df = df.sort_values("reporting_month")

series = df.set_index("reporting_month")["type1_attendances"]
series = series.asfreq("MS")

# Stop if historical months or attendance values are missing
if series.isna().any():
    raise ValueError("Missing months or attendance values found in the series.")

if len(series) != 138:
    raise ValueError(f"Expected 138 observations, found {len(series)}.")


# Fit the selected Holt-Winters Additive model
model = ExponentialSmoothing(
    series,
    trend="add",
    seasonal="add",
    seasonal_periods=12,
    initialization_method="estimated"
)

fitted_model = model.fit(optimized=True)

# Forecast the next three months
forecast = fitted_model.forecast(3)

forecast_df = pd.DataFrame({
    "forecast_month": forecast.index,
    "forecast_attendances": forecast.values
})

# Save the final forecast
forecast_df.to_csv(OUTPUT_FILE, index=False)


# Plot recent historical data and the forecast
plt.figure(figsize=(12, 6))

plt.plot(
    series.tail(24),
    label="Historical Type 1 Attendances"
)

plt.plot(
    forecast,
    marker="o",
    linestyle="--",
    label="Holt-Winters Forecast"
)

plt.title("RGT Type 1 A&E Attendance: Final 3-Month Forecast")
plt.xlabel("Month")
plt.ylabel("Type 1 Attendances")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

chart_file = CHART_FOLDER / "final_holt_winters_forecast.png"
plt.savefig(chart_file, dpi=300)
plt.close()


# Display forecast results and saved locations
print("\n--- FINAL HOLT-WINTERS FORECAST ---")
print(forecast_df.to_string(index=False))

print("\nSaved forecast:", OUTPUT_FILE)
print("Saved chart:", chart_file)
