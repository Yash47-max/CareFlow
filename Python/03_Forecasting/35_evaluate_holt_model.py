import sys
sys.path.insert(0, r"E:\CareFlow_Python_Packages")  # Use the working Statsmodels installation on E:

import pandas as pd
import numpy as np
from statsmodels.tsa.holtwinters import ExponentialSmoothing



# Load the monthly forecasting series
file_path = "../Data/Processed/nhs_rgt_type1_forecasting_series.csv"
df = pd.read_csv(file_path, parse_dates=["reporting_month"])

df = df.sort_values("reporting_month").reset_index(drop=True)

# Monthly attendance values
series = df["type1_attendances"].astype(float)

# Same evaluation period used by baseline models
evaluation_start = len(series) - 24

results = []

# Rolling-origin evaluation: fit only on data available at each origin
for target_idx in range(evaluation_start, len(series)):

    for horizon in [1, 2, 3]:

        origin_idx = target_idx - horizon

        # Training data ends at the forecast origin
        train = series.iloc[:origin_idx + 1]

        actual = series.iloc[target_idx]

        # Holt additive trend model
        model = ExponentialSmoothing(
            train,
            trend="add",
            seasonal=None,
            initialization_method="estimated"
        )

        fitted_model = model.fit(optimized=True)

        # Forecast the required horizon
        forecast = fitted_model.forecast(horizon)
        predicted = float(forecast.iloc[-1])

        results.append({
            "target_month": df.loc[target_idx, "reporting_month"],
            "forecast_origin": df.loc[origin_idx, "reporting_month"],
            "horizon_months": horizon,
            "model": "Holt Additive Trend",
            "actual": actual,
            "predicted": predicted
        })

# Create prediction DataFrame
predictions = pd.DataFrame(results)

# Calculate evaluation metrics
metrics = []

for horizon, group in predictions.groupby("horizon_months"):

    actual = group["actual"]
    predicted = group["predicted"]

    mae = np.mean(np.abs(actual - predicted))  # Mean Absolute Error
    rmse = np.sqrt(np.mean((actual - predicted) ** 2))  # Root Mean Squared Error
    mape = np.mean(np.abs((actual - predicted) / actual)) * 100
    mean_error = np.mean(predicted - actual)

    metrics.append({
        "horizon_months": horizon,
        "model": "Holt Additive Trend",
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2),
        "MAPE_percent": round(mape, 2),
        "mean_error": round(mean_error, 2)
    })

metrics_df = pd.DataFrame(metrics)

# Save outputs
predictions.to_csv(
    "../Data/Processed/nhs_rgt_holt_predictions.csv",
    index=False
)

metrics_df.to_csv(
    "../Data/Processed/nhs_rgt_holt_metrics.csv",
    index=False
)

print("\n--- HOLT ADDITIVE TREND MODEL RESULTS ---")
print(metrics_df.to_string(index=False))

print("\nPrediction records:", len(predictions))
print("Evaluation months:", predictions["target_month"].nunique())

print("\nSaved:")
print("nhs_rgt_holt_predictions.csv")
print("nhs_rgt_holt_metrics.csv")
