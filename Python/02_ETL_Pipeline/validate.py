
import pandas as pd

def validate_data(df):

    print("\nSTARTING DATA VALIDATION")
    print("-------------------------")

    # Check 1: Verify expected number of rows
    if len(df) == 16025:
        print("PASS: Expected row count confirmed.")
    else:
        raise ValueError(f"Unexpected row count: {len(df)}")

    # Check 2: Verify required columns
    required_columns = [
        "VMONTH", "VDAYR", "REGION", "REGION_NAME",
        "ARRTIME", "ARRIVAL_HOUR", "WAITTIME", "LOV",
        "IMMEDR", "TRIAGE_CATEGORY", "ADMITHOS", "PATWT",
        "ADISP", "DISCHARGE_DESTINATION", "BOARDED"
    ]

    missing_columns = [
        column for column in required_columns if column not in df.columns
    ]

    if not missing_columns:
        print("PASS: All required columns are present.")
    else:
        raise ValueError(f"Missing columns: {missing_columns}")

    # Check 3: Verify arrival-hour values
    valid_hours = df["ARRIVAL_HOUR"].dropna()

    if valid_hours.between(0, 23).all():
        print("PASS: Arrival-hour values are within 0–23.")
    else:
        raise ValueError("Invalid arrival-hour values detected.")

    # Check 4: Report missing values
    print("\nMissing-value summary:")
    print(df.isna().sum())

    print("\nDATA VALIDATION COMPLETED!")

    return df
