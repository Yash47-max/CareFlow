
import sys
sys.path.insert(0, r"E:\CareFlow_Python_Packages")  # Use working Statsmodels installation

import pandas as pd
import numpy as np
from statsmodels.tsa.holtwinters import ExponentialSmoothing

# Load the monthly forecasting series
file_path = "../Data/Processed/nhs_rgt_type1_forecasting_series.csv"
df = pd.read_csv(file_path, parse_dates=["reporting_month"])
df = df.sort_values("reporting_month").reset_index(drop=True)

series = df["type1_attendances"].astype(float)

# Use the same final 24 months as our previous model evaluations
evaluation_start = len(series) - 24
results = []

# Perform rolling-origin evaluation
for target_idx in range(evaluation_start, len(series)):
    for horizon in [1, 2, 3]:

        origin_idx = target_idx - horizon
        train = series.iloc[:origin_idx + 1]
        actual = series.iloc[target_idx]

        # Fit Holt's additive trend with damping
        model = ExponentialSmoothing(
            train,
            trend="add",
            damped_trend=True,
            seasonal=None,
            initialization_method="estimated"
        )

        fitted_model = model.fit(optimized=True)

        # Forecast the required number of months
        forecast = fitted_model.forecast(horizon)
        predicted = float(forecast.iloc[-1])

        results.append({
            "target_month": df.loc[target_idx, "reporting_month"],
            "forecast_origin": df.loc[origin_idx, "reporting_month"],
            "horizon_months": horizon,
            "model": "Damped Holt Additive Trend",
            "actual": actual,
            "predicted": predicted
        })

# Convert predictions into a DataFrame
predictions = pd.DataFrame(results)

# Calculate evaluation metrics
metrics = []

for horizon, group in predictions.groupby("horizon_months"):

    actual = group["actual"]
    predicted = group["predicted"]

    mae = np.mean(np.abs(actual - predicted))
    rmse = np.sqrt(np.mean((actual - predicted) ** 2))
    mape = np.mean(np.abs((actual - predicted) / actual)) * 100
    mean_error = np.mean(predicted - actual)

    metrics.append({
        "horizon_months": horizon,
        "model": "Damped Holt Additive Trend",
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2),
        "MAPE_percent": round(mape, 2),
        "mean_error": round(mean_error, 2)
    })

metrics_df = pd.DataFrame(metrics)

# Save predictions and evaluation metrics
predictions.to_csv(
    "../Data/Processed/nhs_rgt_damped_holt_predictions.csv",
    index=False
)

metrics_df.to_csv(
    "../Data/Processed/nhs_rgt_damped_holt_metrics.csv",
    index=False
)

# Display results
print("\n--- DAMPED HOLT ADDITIVE TREND RESULTS ---")
print(metrics_df.to_string(index=False))

print("\nPrediction records:", len(predictions))
print("Evaluation months:", predictions["target_month"].nunique())

print("\nSaved:")
print("nhs_rgt_damped_holt_predictions.csv")
print("nhs_rgt_damped_holt_metrics.csv")
