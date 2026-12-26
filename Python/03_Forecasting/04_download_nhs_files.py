from pathlib import Path
import requests

# Locate the raw NHS data folder
DATA_FOLDER = (
    Path(__file__).resolve().parents[2]
    / "Data"
    / "Raw"
    / "NHS_England_AE"
)

# Create the folder if it does not exist
DATA_FOLDER.mkdir(parents=True, exist_ok=True)

# Verified official NHS England download
DOWNLOADS = {
    "January-2016-AE-by-provider-3rN3I.xls":
    "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2015/08/January-2016-AE-by-provider-3rN3I.xls",

"February-2016-AE-by-provider-1gWNy-Revised-11082016.xls":
    "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2015/08/February-2016-AE-by-provider-1gWNy-Revised-11082016.xls",

"March-2016-AE-by-provider-9g0dQ-Revised-11082016.xls":
    "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2015/08/March-2016-AE-by-provider-9g0dQ-Revised-11082016.xls",
}

# Download each file
for filename, url in DOWNLOADS.items():

    file_path = DATA_FOLDER / filename

    # Skip files that are already downloaded
    if file_path.exists():
        print(f"Already exists: {filename}")
        continue

    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()

        # Check that the response is an Excel file
        if "excel" not in response.headers.get("Content-Type", "").lower():
            raise ValueError("The URL did not return an Excel file.")

        # Save the downloaded file
        file_path.write_bytes(response.content)

        print(f"Downloaded: {filename}")
        print(f"File size: {len(response.content)} bytes")

    except Exception as error:
        print(f"Download failed: {filename}")
        print("Reason:", error)
        