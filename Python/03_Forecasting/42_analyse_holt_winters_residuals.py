import pandas as pd
import numpy as np

# Load additive Holt-Winters predictions
file_path = "../Data/Processed/nhs_rgt_holt_winters_predictions.csv"

df = pd.read_csv(file_path, parse_dates=["target_month"])

# Calculate prediction errors
df["error"] = df["predicted"] - df["actual"]

# Extract calendar month and target year
df["target_month_number"] = df["target_month"].dt.month
df["target_year"] = df["target_month"].dt.year

# Analyse errors by calendar month and forecast horizon
monthly_residuals = (
    df.groupby(["target_month_number", "horizon_months"])
    .agg(
        observations=("error", "count"),
        mean_error=("error", "mean"),
        MAE=("error", lambda x: x.abs().mean()),
        RMSE=("error", lambda x: np.sqrt((x ** 2).mean()))
    )
    .reset_index()
)

# Round numerical metrics
metric_columns = ["mean_error", "MAE", "RMSE"]
monthly_residuals[metric_columns] = monthly_residuals[metric_columns].round(2)

# Display results
print("\n--- ADDITIVE HOLT-WINTERS RESIDUALS BY MONTH AND HORIZON ---")
print(monthly_residuals.to_string(index=False))

# Save results
monthly_residuals.to_csv(
    "../Data/Processed/nhs_rgt_holt_winters_residuals_by_month_horizon.csv",
    index=False
)

print("\nSaved monthly residual analysis.")