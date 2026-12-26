
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load the detailed baseline predictions
FILE_PATH = Path("../Data/Processed/nhs_rgt_baseline_predictions.csv")
df = pd.read_csv(FILE_PATH)

# Calculate MAE for each model and horizon
df["absolute_error"] = (
    df["actual"] - df["predicted"]
).abs()

summary = (
    df.groupby(["horizon_months", "model"])["absolute_error"]
    .mean()
    .reset_index(name="MAE")
)

# Prepare data for the chart
pivot_df = summary.pivot(
    index="horizon_months",
    columns="model",
    values="MAE"
)

# Plot model comparison
ax = pivot_df.plot(
    kind="bar",
    figsize=(11, 6),
    width=0.8
)

plt.title("Baseline Forecasting Model Comparison")
plt.xlabel("Forecast Horizon (Months)")
plt.ylabel("Mean Absolute Error (Attendances)")
plt.xticks(rotation=0)
plt.legend(title="Forecast Model")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.show()


