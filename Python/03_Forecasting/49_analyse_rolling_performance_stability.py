
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_expanding_window_predictions.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_rolling_12_month_performance.csv"
)

WINDOW = 12

df = pd.read_csv(INPUT_FILE, parse_dates=["target_month"])

results = []

for (model, horizon), group in df.groupby(
    ["model", "horizon_months"]
):
    group = group.sort_values("target_month").copy()

    rolling = pd.DataFrame({
        "target_month": group["target_month"],
        "model": model,
        "horizon_months": horizon,
        "rolling_start_month": group["target_month"].shift(WINDOW - 1),
        "observations": group["absolute_error"].rolling(
    WINDOW, min_periods=WINDOW
).count(),
        "rolling_MAE": group["absolute_error"].rolling(
            WINDOW, min_periods=WINDOW
        ).mean(),
        "rolling_RMSE": (
            group["squared_error"].rolling(
                WINDOW, min_periods=WINDOW
            ).mean() ** 0.5
        ),
        "rolling_MAPE": group["absolute_percentage_error"].rolling(
            WINDOW, min_periods=WINDOW
        ).mean(),
        "rolling_mean_error": group["error"].rolling(
            WINDOW, min_periods=WINDOW
        ).mean()
    })

    results.append(rolling)

final_df = pd.concat(results, ignore_index=True)

final_df = final_df.dropna(
    subset=["rolling_MAE"]
)

final_df = final_df.sort_values(
    ["target_month", "horizon_months", "model"]
)

print("\n--- ROLLING 12-MONTH PERFORMANCE ---")
print(final_df.tail(18).to_string(index=False))

latest = (
    final_df.sort_values("target_month")
    .groupby(["horizon_months", "model"])
    .tail(1)
    .sort_values(["horizon_months", "model"])
)

print("\n--- LATEST ROLLING PERFORMANCE ---")
print(latest.to_string(index=False))

final_df.to_csv(OUTPUT_FILE, index=False)

print(f"\nSaved: {OUTPUT_FILE.name}")
print(f"Rolling evaluation rows: {len(final_df)}")
