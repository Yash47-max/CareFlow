
import pandas as pd
import numpy as np
from pathlib import Path

# Load the verified forecasting dataset
FILE_PATH = Path("../Data/Processed/nhs_rgt_type1_forecasting_series.csv")
df = pd.read_csv(FILE_PATH, parse_dates=["reporting_month"])

df = df.sort_values("reporting_month").reset_index(drop=True)

# Extract the actual attendance values
values = df["type1_attendances"].to_numpy(dtype=float)
dates = df["reporting_month"]

# Reserve the latest 24 months for evaluation
evaluation_months = 24
evaluation_start = len(df) - evaluation_months

print("Total observations:", len(df))
print("Evaluation months:", evaluation_months)
print("Evaluation period:", dates.iloc[evaluation_start].date(),
      "to", dates.iloc[-1].date())

# Forecasting horizons
horizons = [1, 2, 3]

# Store model predictions
predictions = []

# Expanding-window time-based evaluation
for horizon in horizons:

    for target_index in range(evaluation_start, len(df)):

        # Forecast origin: last available observation
        origin_index = target_index - horizon

        # Actual attendance for the target month
        actual = values[target_index]

        # 1. Naive forecast
        naive_prediction = values[origin_index]

        # 2. Seasonal Naive forecast
        seasonal_prediction = values[target_index - 12]

        # 3. Three-month moving average
        moving_average_prediction = np.mean(
            values[origin_index - 2:origin_index + 1]
        )

        # Store predictions
        model_predictions = {
            "Naive": naive_prediction,
            "Seasonal Naive": seasonal_prediction,
            "3-month Moving Average": moving_average_prediction
        }

        for model_name, prediction in model_predictions.items():

            predictions.append({
                "target_month": dates.iloc[target_index],
                "forecast_origin": dates.iloc[origin_index],
                "horizon_months": horizon,
                "model": model_name,
                "actual": actual,
                "predicted": prediction
            })

# Convert predictions into a DataFrame
results = pd.DataFrame(predictions)

# Calculate evaluation metrics
def calculate_metrics(group):

    actual = group["actual"].to_numpy()
    predicted = group["predicted"].to_numpy()

    errors = actual - predicted

    mae = np.mean(np.abs(errors))
    rmse = np.sqrt(np.mean(errors ** 2))
    mape = np.mean(np.abs(errors / actual)) * 100

    return pd.Series({
        "MAE": mae,
        "RMSE": rmse,
        "MAPE_percent": mape
    })

# Compare models separately for each forecast horizon
summary = (
    results.groupby(["horizon_months", "model"])
    .apply(calculate_metrics, include_groups=False)
    .reset_index()
)

summary[["MAE", "RMSE", "MAPE_percent"]] = (
    summary[["MAE", "RMSE", "MAPE_percent"]].round(2)
)

print("\n--- BASELINE MODEL COMPARISON ---")
print(summary.to_string(index=False))

# Identify the best model for each horizon using MAE
print("\n--- BEST MODEL BY FORECAST HORIZON (MAE) ---")

for horizon in horizons:

    horizon_results = summary[
        summary["horizon_months"] == horizon
    ]

    best_model = horizon_results.loc[
        horizon_results["MAE"].idxmin()
    ]

    print(
        f"{horizon}-month horizon: "
        f"{best_model['model']} "
        f"(MAE: {best_model['MAE']})"
    )

# Save detailed predictions for future analysis
OUTPUT_PATH = Path(
    "../Data/Processed/nhs_rgt_baseline_predictions.csv"
)

results.to_csv(OUTPUT_PATH, index=False)

print("\nDetailed predictions saved:", OUTPUT_PATH)
print("Total predictions evaluated:", len(results))
