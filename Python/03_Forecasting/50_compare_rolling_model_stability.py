
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_rolling_12_month_performance.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_rolling_model_comparison.csv"
)

df = pd.read_csv(INPUT_FILE, parse_dates=["target_month"])

# Compare the two models for the same month and horizon.
paired = df.pivot(
    index=["target_month", "horizon_months"],
    columns="model",
    values=["rolling_MAE", "rolling_RMSE", "rolling_MAPE"]
).reset_index()

# Flatten the multi-level column names.
paired.columns = [
    "_".join(str(part) for part in col if str(part) != "")
    if isinstance(col, tuple) else col
    for col in paired.columns
]

# Positive improvement means Holt-Winters performs better.
paired["MAE_improvement"] = (
    paired["rolling_MAE_3-month Moving Average"]
    - paired["rolling_MAE_Holt-Winters Additive"]
)

paired["RMSE_improvement"] = (
    paired["rolling_RMSE_3-month Moving Average"]
    - paired["rolling_RMSE_Holt-Winters Additive"]
)

paired["MAPE_improvement"] = (
    paired["rolling_MAPE_3-month Moving Average"]
    - paired["rolling_MAPE_Holt-Winters Additive"]
)

paired["MAE_improvement_percent"] = (
    paired["MAE_improvement"]
    / paired["rolling_MAE_3-month Moving Average"]
) * 100

paired["winner"] = paired["MAE_improvement"].apply(
    lambda value: "Holt-Winters Win" if value > 0
    else "Moving Average Win" if value < 0
    else "Tie"
)

# Summarise rolling-window comparisons by forecast horizon.
summary = (
    paired.groupby("horizon_months")
    .agg(
        rolling_windows=("MAE_improvement", "count"),
        holt_winters_wins=("winner", lambda x: (x == "Holt-Winters Win").sum()),
        moving_average_wins=("winner", lambda x: (x == "Moving Average Win").sum()),
        mean_MAE_improvement=("MAE_improvement", "mean"),
        median_MAE_improvement=("MAE_improvement", "median"),
        mean_MAE_improvement_percent=("MAE_improvement_percent", "mean")
    )
    .reset_index()
)

print("\n--- ROLLING MODEL COMPARISON BY HORIZON ---")
print(summary.to_string(index=False))

print("\n--- LATEST ROLLING MODEL COMPARISON ---")
print(paired.sort_values("target_month").tail(6).to_string(index=False))

paired.to_csv(OUTPUT_FILE, index=False)

print(f"\nSaved: {OUTPUT_FILE.name}")
