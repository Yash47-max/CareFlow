import sys
sys.path.insert(0, r"E:\CareFlow_Python_Packages")

import pandas as pd
import numpy as np
from statsmodels.tsa.holtwinters import ExponentialSmoothing

# Load forecasting series
df = pd.read_csv(
    "../Data/Processed/nhs_rgt_type1_forecasting_series.csv",
    parse_dates=["reporting_month"]
)

df = df.sort_values("reporting_month")

series = df.set_index("reporting_month")["type1_attendances"]

# Evaluation settings
evaluation_months = 24
horizons = [1, 2, 3]

actual_months = series.index[-evaluation_months:]

results = []

# Rolling-origin evaluation
for target_month in actual_months:

    actual = series.loc[target_month]

    for horizon in horizons:

        forecast_origin = target_month - pd.DateOffset(
            months=horizon
        )

        train = series.loc[:forecast_origin]

        # Fit multiplicative Holt-Winters model
        model = ExponentialSmoothing(
            train,
            trend="add",
            seasonal="mul",
            seasonal_periods=12,
            initialization_method="estimated"
        )

        fitted_model = model.fit(optimized=True)

        forecast = fitted_model.forecast(horizon)

        predicted = forecast.iloc[-1]

        results.append({
            "target_month": target_month,
            "forecast_origin": forecast_origin,
            "horizon_months": horizon,
            "actual": actual,
            "predicted": predicted
        })

# Convert results to DataFrame
predictions = pd.DataFrame(results)

# Calculate errors
predictions["error"] = (
    predictions["predicted"] - predictions["actual"]
)

predictions["absolute_error"] = predictions["error"].abs()

predictions["squared_error"] = predictions["error"] ** 2

predictions["percentage_error"] = (
    predictions["absolute_error"] /
    predictions["actual"] * 100
)

# Calculate metrics by horizon
metrics = (
    predictions.groupby("horizon_months")
    .agg(
        observations=("actual", "count"),
        MAE=("absolute_error", "mean"),
        RMSE=("squared_error", lambda x: np.sqrt(x.mean())),
        MAPE_percent=("percentage_error", "mean"),
        mean_error=("error", "mean")
    )
    .reset_index()
)

# Round metrics
metric_columns = [
    "MAE", "RMSE", "MAPE_percent", "mean_error"
]

metrics[metric_columns] = metrics[metric_columns].round(2)

print("\n--- HOLT-WINTERS MULTIPLICATIVE RESULTS ---")
print(metrics.to_string(index=False))

# Save results
predictions.to_csv(
    "../Data/Processed/nhs_rgt_holt_winters_multiplicative_predictions.csv",
    index=False
)

metrics.to_csv(
    "../Data/Processed/nhs_rgt_holt_winters_multiplicative_metrics.csv",
    index=False
)

print("\nSaved prediction and metric files.")