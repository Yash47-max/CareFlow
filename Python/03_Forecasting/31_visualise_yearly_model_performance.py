import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load yearly forecast error analysis
FILE_PATH = Path(
    "../Data/Processed/nhs_rgt_forecast_errors_by_year.csv"
)
df = pd.read_csv(FILE_PATH)

# Calculate average MAE across forecast horizons
yearly_summary = (
    df.groupby(["target_year", "model"])["MAE"]
    .mean()
    .reset_index()
)

# Prepare chart data
pivot_df = yearly_summary.pivot(
    index="target_year",
    columns="model",
    values="MAE"
)

# Create grouped bar chart
ax = pivot_df.plot(
    kind="bar",
    figsize=(11, 6),
    width=0.8
)

plt.title("Average Forecast Model Performance by Year")
plt.xlabel("Evaluation Year")
plt.ylabel("Average MAE (Attendances)")
plt.xticks(rotation=0)
plt.legend(title="Forecast Model")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.show()