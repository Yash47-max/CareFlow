
from pathlib import Path
import sys

# Allow Python to find Statsmodels installed on the E: drive
sys.path.insert(0, r"E:\CareFlow_Python_Packages")

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_type1_forecasting_series.csv"
)

OUTPUT_FOLDER = PROJECT_ROOT / "Data" / "Processed"

# Load and prepare monthly attendance data
df = pd.read_csv(INPUT_FILE)

df["reporting_month"] = pd.to_datetime(df["reporting_month"])
df = df.sort_values("reporting_month")

series = df.set_index("reporting_month")["type1_attendances"]
series = series.astype(float)

# Ensure monthly frequency
series = series.asfreq("MS")

if series.isna().any():
    raise ValueError("Missing monthly attendance values found.")

if len(series) < 60:
    raise ValueError("At least 60 months of training data are required.")

# Common evaluation period for all models and horizons
target_months = pd.date_range(
    start="2020-08-01",
    end=series.index.max(),
    freq="MS"
)

horizons = [1, 2, 3]
prediction_rows = []

# Expanding-window rolling-origin evaluation
for target_month in target_months:

    actual = series.loc[target_month]

    for horizon in horizons:

        # Training data ends at the forecast origin
        forecast_origin = (
            target_month - pd.DateOffset(months=horizon)
        )

        train = series.loc[:forecast_origin]

        if len(train) < 60:
            raise ValueError(
                f"Insufficient training data for {target_month}"
            )

        # Model 1: Additive Holt-Winters
        hw_model = ExponentialSmoothing(
            train,
            trend="add",
            seasonal="add",
            seasonal_periods=12,
            initialization_method="estimated"
        )

        hw_fit = hw_model.fit(optimized=True)

        hw_forecast = hw_fit.forecast(horizon)
        hw_prediction = float(hw_forecast.iloc[-1])

        # Model 2: 3-month Moving Average
        ma_prediction = float(train.tail(3).mean())

        # Store predictions from both models
        prediction_rows.append({
            "target_month": target_month,
            "forecast_origin": forecast_origin,
            "horizon_months": horizon,
            "model": "Holt-Winters Additive",
            "actual": actual,
            "predicted": hw_prediction
        })

        prediction_rows.append({
            "target_month": target_month,
            "forecast_origin": forecast_origin,
            "horizon_months": horizon,
            "model": "3-month Moving Average",
            "actual": actual,
            "predicted": ma_prediction
        })

# Create predictions dataframe
predictions = pd.DataFrame(prediction_rows)

predictions["error"] = (
    predictions["predicted"] - predictions["actual"]
)

predictions["absolute_error"] = predictions["error"].abs()

predictions["squared_error"] = (
    predictions["error"] ** 2
)

predictions["absolute_percentage_error"] = (
    predictions["absolute_error"]
    / predictions["actual"].abs()
) * 100

# Calculate model performance by forecast horizon
metrics = (
    predictions
    .groupby(["horizon_months", "model"])
    .agg(
        observations=("actual", "count"),
        MAE=("absolute_error", "mean"),
        MSE=("squared_error", "mean"),
        MAPE_percent=("absolute_percentage_error", "mean"),
        mean_error=("error", "mean")
    )
    .reset_index()
)

metrics["RMSE"] = np.sqrt(metrics["MSE"])
metrics = metrics.drop(columns="MSE")

metrics = metrics.sort_values(
    ["horizon_months", "MAE"]
)

# Save outputs
predictions.to_csv(
    OUTPUT_FOLDER / "nhs_rgt_expanding_window_predictions.csv",
    index=False
)

metrics.to_csv(
    OUTPUT_FOLDER / "nhs_rgt_expanding_window_metrics.csv",
    index=False
)

# Display results
print("\n--- EXPANDING-WINDOW BACKTESTING ---")

print(
    "Evaluation period:",
    target_months.min().strftime("%B %Y"),
    "to",
    target_months.max().strftime("%B %Y")
)

print("Initial training window: 60 months")
print("Forecast horizons: 1, 2 and 3 months")
print("Models: Additive Holt-Winters and 3-month Moving Average")

print("\n--- MODEL PERFORMANCE ---")
print(metrics.to_string(index=False))

print("\n--- OUTPUT SUMMARY ---")
print("Prediction rows:", len(predictions))
print("Unique target months:", predictions["target_month"].nunique())

print("\nFiles saved:")
print("nhs_rgt_expanding_window_predictions.csv")
print("nhs_rgt_expanding_window_metrics.csv")
