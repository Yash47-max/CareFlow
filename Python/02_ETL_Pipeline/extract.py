
from pathlib import Path
import pandas as pd

def extract_data():
    project_root = Path(__file__).resolve().parents[2]  # Finds the main CareFlow folder

    raw_file = project_root / "Data" / "ed2022-stata.dta"  # Locates the original dataset

    if not raw_file.exists():
        raise FileNotFoundError(f"Dataset not found: {raw_file}")  # Stops if the file is missing

    df = pd.read_stata(raw_file, convert_categoricals=False)  # Reads the original Stata dataset

    print("Data extraction successful!")  # Confirms extraction
    print(f"Dataset shape: {df.shape}")  # Displays rows and columns

    return df  # Sends the extracted data to the next ETL stage

if __name__ == "__main__":  # Checks whether this file is being run directly
    extract_data()          # Executes the extraction function