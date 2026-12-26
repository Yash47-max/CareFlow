import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load forecast error analysis
FILE_PATH = Path(
    "../Data/Processed/nhs_rgt_forecast_error_analysis.csv"
)
df = pd.read_csv(FILE_PATH)

# Prepare data for plotting
pivot_df = df.pivot(
    index="horizon_months",
    columns="model",
    values="mean_error"
)

# Create bias comparison chart
ax = pivot_df.plot(
    kind="bar",
    figsize=(11, 6),
    width=0.8
)

# Add zero reference line
plt.axhline(y=0, color="black", linewidth=1)

plt.title("Forecast Bias Comparison")
plt.xlabel("Forecast Horizon (Months)")
plt.ylabel("Mean Forecast Error (Predicted - Actual)")
plt.xticks(rotation=0)
plt.legend(title="Forecast Model")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.show()
