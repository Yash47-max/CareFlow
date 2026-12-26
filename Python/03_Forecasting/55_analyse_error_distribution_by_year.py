
from pathlib import Path
import numpy as np
import pandas as pd

# --------------------------------------------------
# 1. Define project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]  # Locate the CareFlow root folder

DATA_FOLDER = PROJECT_ROOT / "Data" / "Processed"  # Set the processed data folder

INPUT_FILE = DATA_FOLDER / "nhs_rgt_expanding_window_predictions.csv"  # Existing prediction results

OUTPUT_FILE = DATA_FOLDER / "nhs_rgt_error_distribution_by_year.csv"  # Yearly error summary


# --------------------------------------------------
# 2. Load prediction data
# --------------------------------------------------

df = pd.read_csv(INPUT_FILE)  # Load the expanding-window predictions

df["target_month"] = pd.to_datetime(df["target_month"])  # Convert target month into datetime

df["target_year"] = df["target_month"].dt.year  # Extract the year being forecast


# --------------------------------------------------
# 3. Calculate yearly error metrics
# --------------------------------------------------

results = (
    df.groupby(["target_year", "horizon_months", "model"])
    .agg(
        observations=("actual", "count"),  # Count evaluated forecasts
        MAE=("absolute_error", "mean"),  # Average absolute forecasting error
        RMSE=("squared_error", lambda x: np.sqrt(x.mean())),  # Square root of mean squared error
        MAPE=("absolute_percentage_error", "mean"),  # Average absolute percentage error
        mean_error=("error", "mean")  # Average signed error: predicted minus actual
    )
    .reset_index()
)


# --------------------------------------------------
# 4. Format and sort results
# --------------------------------------------------

metric_columns = ["MAE", "RMSE", "MAPE", "mean_error"]  # Select numerical metric columns

results[metric_columns] = results[metric_columns].round(2)  # Round metrics to two decimals

results = results.sort_values(
    ["target_year", "horizon_months", "model"]
)  # Keep results in a consistent order


# --------------------------------------------------
# 5. Save and display results
# --------------------------------------------------

results.to_csv(OUTPUT_FILE, index=False)  # Save yearly metrics as a CSV file

print("\n--- FORECAST ERROR DISTRIBUTION BY YEAR ---")
print(results.to_string(index=False))

print(f"\nSaved: {OUTPUT_FILE}")  # Display the saved output location
