
import pandas as pd

# Load Holt-Winters prediction results
file_path = "../Data/Processed/nhs_rgt_holt_winters_predictions.csv"

df = pd.read_csv(file_path, parse_dates=["target_month"])

# Calculate prediction errors
df["error"] = df["predicted"] - df["actual"]
df["absolute_error"] = df["error"].abs()
df["squared_error"] = df["error"] ** 2

# Extract target year
df["target_year"] = df["target_month"].dt.year

# Analyse performance by year and forecast horizon
yearly_metrics = (
    df.groupby(["target_year", "horizon_months"])
    .agg(
        observations=("actual", "count"),
        MAE=("absolute_error", "mean"),
        RMSE=("squared_error", lambda x: (x.mean()) ** 0.5),
        mean_error=("error", "mean")
    )
    .reset_index()
)

# Round the results
metric_columns = ["MAE", "RMSE", "mean_error"]
yearly_metrics[metric_columns] = yearly_metrics[metric_columns].round(2)

# Display results
print("\n--- HOLT-WINTERS YEARLY PERFORMANCE ---")
print(yearly_metrics.to_string(index=False))

# Save results
yearly_metrics.to_csv(
    "../Data/Processed/nhs_rgt_holt_winters_yearly_performance.csv",
    index=False
)

print("\nSaved:")
print("nhs_rgt_holt_winters_yearly_performance.csv")
