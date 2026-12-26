import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load yearly forecast error analysis
FILE_PATH = Path(
    "../Data/Processed/nhs_rgt_forecast_errors_by_year.csv"
)
df = pd.read_csv(FILE_PATH)

# Create three charts, one for each year
fig, axes = plt.subplots(1, 3, figsize=(17, 5))

years = [2024, 2025, 2026]

for ax, year in zip(axes, years):

    # Filter records for the selected year
    year_df = df[df["target_year"] == year]

    # Prepare model comparison by forecast horizon
    pivot_df = year_df.pivot(
        index="horizon_months",
        columns="model",
        values="MAE"
    )

    # Plot MAE for each model
    pivot_df.plot(
        marker="o",
        linewidth=2,
        ax=ax
    )

    ax.set_title(f"Evaluation Year: {year}")
    ax.set_xlabel("Forecast Horizon (Months)")
    ax.set_ylabel("MAE (Attendances)")
    ax.set_xticks([1, 2, 3])
    ax.grid(alpha=0.3)

# Add overall title
fig.suptitle(
    "Forecast Model Performance Across Horizons",
    fontsize=14
)

# Adjust layout
plt.tight_layout()

plt.show()