
import pandas as pd

# Folder containing the model evaluation results
data_folder = "../Data/Processed/"

# Load evaluation metrics from all five models
files = {
    "Naive": "nhs_rgt_baseline_predictions.csv",
    "Holt Additive Trend": "nhs_rgt_holt_metrics.csv",
    "Damped Holt Additive Trend": "nhs_rgt_damped_holt_metrics.csv",
    "Holt-Winters Additive": "nhs_rgt_holt_winters_metrics.csv"
}

# Load Holt-Winters model metrics
holt_winters = pd.read_csv(
    data_folder + files["Holt-Winters Additive"]
)

# Load baseline metrics separately from the prediction file
baseline = pd.read_csv(data_folder + files["Naive"])

# Calculate baseline metrics from prediction records
baseline["error"] = baseline["predicted"] - baseline["actual"]
baseline["absolute_error"] = baseline["error"].abs()
baseline["squared_error"] = baseline["error"] ** 2
baseline["absolute_percentage_error"] = (
    baseline["absolute_error"] / baseline["actual"]
) * 100

baseline_metrics = (
    baseline.groupby(["horizon_months", "model"])
    .agg(
        MAE=("absolute_error", "mean"),
        RMSE=("squared_error", lambda x: (x.mean()) ** 0.5),
        MAPE_percent=("absolute_percentage_error", "mean"),
        mean_error=("error", "mean")
    )
    .reset_index()
)

# Load Holt model metrics
holt = pd.read_csv(data_folder + files["Holt Additive Trend"])

# Load Damped Holt model metrics
damped_holt = pd.read_csv(data_folder + files["Damped Holt Additive Trend"])

# Combine all model results
comparison = pd.concat(
    [baseline_metrics, holt, damped_holt, holt_winters],
    ignore_index=True
)

# Round numerical metrics
metric_columns = ["MAE", "RMSE", "MAPE_percent", "mean_error"]
comparison[metric_columns] = comparison[metric_columns].round(2)

# Sort by horizon and MAE
comparison = comparison.sort_values(
    ["horizon_months", "MAE"]
).reset_index(drop=True)

# Identify the best model at each horizon using MAE
best_models = (
    comparison.loc[comparison.groupby("horizon_months")["MAE"].idxmin()]
    .reset_index(drop=True)
)

# Save consolidated results
comparison.to_csv(
    data_folder + "nhs_rgt_all_model_comparison.csv",
    index=False
)

best_models.to_csv(
    data_folder + "nhs_rgt_best_model_by_horizon.csv",
    index=False
)

# Display results
print("\n--- ALL FORECASTING MODELS COMPARISON ---")
print(comparison.to_string(index=False))

print("\n--- BEST MODEL BY FORECAST HORIZON ---")
print(best_models.to_string(index=False))

print("\nSaved:")
print("nhs_rgt_all_model_comparison.csv")
print("nhs_rgt_best_model_by_horizon.csv")
