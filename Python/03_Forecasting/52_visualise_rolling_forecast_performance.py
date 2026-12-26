
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "nhs_rgt_rolling_12_month_performance.csv"
)

OUTPUT_FOLDER = (
    PROJECT_ROOT
    / "Data"
    / "Processed"
    / "Forecast_Charts"
)

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE, parse_dates=["target_month"])

# Define the metrics to visualise.
metrics = {
    "rolling_MAE": "Rolling MAE",
    "rolling_RMSE": "Rolling RMSE",
    "rolling_MAPE": "Rolling MAPE (%)",
    "rolling_mean_error": "Rolling Mean Forecast Error"
}

models = [
    "Holt-Winters Additive",
    "3-month Moving Average"
]

# Create one chart for each forecast horizon.
for horizon in [1, 2, 3]:

    horizon_df = df[
        df["horizon_months"] == horizon
    ]

    # Create a separate figure for each metric.
    for metric, title in metrics.items():

        plt.figure(figsize=(12, 6))

        for model in models:

            model_df = horizon_df[
                horizon_df["model"] == model
            ].sort_values("target_month")

            plt.plot(
                model_df["target_month"],
                model_df[metric],
                label=model,
                linewidth=2
            )

        # Zero line helps interpret forecast bias.
        if metric == "rolling_mean_error":
            plt.axhline(y=0, linestyle="--", linewidth=1)

        plt.title(
            f"{title} — {horizon}-Month Forecast Horizon"
        )
        plt.xlabel("Target Month")
        plt.ylabel(title)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()

        output_file = (
            OUTPUT_FOLDER
            / f"horizon_{horizon}_{metric}.png"
        )

        plt.savefig(output_file, dpi=150)
        plt.close()

        print(f"Saved: {output_file.name}")

print("\nAll rolling performance charts generated successfully.")
