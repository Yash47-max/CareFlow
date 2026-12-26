
import pandas as pd

def transform_data(df):
    df = df.copy()  # Protects the original extracted DataFrame

    # Replace special missing-value codes
    missing_codes = {
        "WAITTIME": [-9, -7],
        "LOV": [-9],
        "BOARDED": [-9, -7]
    }

    for column, codes in missing_codes.items():
        df[column] = df[column].replace(codes, pd.NA)

    # Replace the special missing arrival-time code
    df["ARRTIME"] = df["ARRTIME"].replace("-9", pd.NA)

    # Convert HHMM arrival time into a datetime value
    arrival_time = pd.to_datetime(
        df["ARRTIME"],
        format="%H%M",
        errors="coerce"
    )

    # Extract only the hour from the arrival time
    df["ARRIVAL_HOUR"] = arrival_time.dt.hour

    # Convert region codes into readable region names
    region_mapping = {
        1: "Northeast",
        2: "Midwest",
        3: "South",
        4: "West"
    }

    df["REGION_NAME"] = df["REGION"].map(region_mapping)

    # Define readable names for triage codes
    triage_mapping = {
        -9: "Blank",
        -8: "Unknown",
         0: "No Triage Reported",
         1: "Immediate",
         2: "Emergent",
         3: "Urgent",
         4: "Semi-Urgent",
         5: "Nonurgent",
         7: "ED Does Not Conduct Triage"
    }

    # Create readable triage categories
    df["TRIAGE_CATEGORY"] = df["IMMEDR"].map(triage_mapping)

        # Replace special missing-value codes in discharge destination
    df["ADISP"] = df["ADISP"].replace([-9, -8, -7], pd.NA)

    # Map discharge destination codes to readable categories
    adisp_mapping = {
        1: "Home/Residence",
        2: "Nursing Home",
        3: "Transfer to Another Facility",
        4: "Other"
    }

    df["DISCHARGE_DESTINATION"] = df["ADISP"].map(adisp_mapping)

    # Select the 15 required columns for CareFlow
    required_columns = [
        "VMONTH",
        "VDAYR",
        "REGION",
        "REGION_NAME",
        "ARRTIME",
        "ARRIVAL_HOUR",
        "WAITTIME",
        "LOV",
        "IMMEDR",
        "TRIAGE_CATEGORY",
        "ADMITHOS",
        "PATWT",
        "ADISP",
        "DISCHARGE_DESTINATION",
        "BOARDED"
    ]

    # Keep only the required columns
    df = df[required_columns].copy()

    print("Final curated dataset created successfully!")
    print(f"Final dataset shape: {df.shape}")

    return df