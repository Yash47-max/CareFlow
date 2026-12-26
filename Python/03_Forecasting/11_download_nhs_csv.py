
from pathlib import Path
import requests

# Locate the raw NHS data folder
DATA_FOLDER = (
    Path(__file__).resolve().parents[2]
    / "Data"
    / "Raw"
    / "NHS_England_AE"
)

# Official NHS England CSV download links
DOWNLOADS = {
    "April_2019.csv": (
        "https://www.england.nhs.uk/statistics/wp-content/"
        "uploads/sites/2/2020/08/"
        "Monthly-AE-April-2019-revised-220720-ab123.csv"
    ),
    "May_2019.csv": (
        "https://www.england.nhs.uk/statistics/wp-content/"
        "uploads/sites/2/2020/08/"
        "Monthly-AE-May-2019-revised-220720-de345.csv"
    ),

    "June_2019.csv": (
        "https://www.england.nhs.uk/statistics/wp-content/"
        "uploads/sites/2/2020/08/"
        "Monthly-AE-June-2019-revised-210720-df453.csv"
    ),
    "July_2019.csv": (
        "https://www.england.nhs.uk/statistics/wp-content/"
        "uploads/sites/2/2020/08/"
        "Monthly-AE-July-2019-revised-210720-cd305.csv"
    ),
    "August_2019.csv": (
        "https://www.england.nhs.uk/statistics/wp-content/"
        "uploads/sites/2/2020/08/"
        "Monthly-AE-August-2019-revised-210720-gh920.csv"
    ),
            "September_2019.csv": (
        "https://www.england.nhs.uk/statistics/wp-content/"
        "uploads/sites/2/2020/08/"
        "Monthly-September-2019-revised-210720-jh930.csv"
    ),

    "October_2019.csv": (
        "https://www.england.nhs.uk/statistics/wp-content/"
        "uploads/sites/2/2020/08/"
        "Monthly-October-2019-revised-210720-dr302.csv"
    ),
    "November_2019.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2020/08/Monthly-AE-November-2019-revised-220720-fr452.csv",

    "December_2019.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2020/08/Monthly-AE-December-2019-revised-220720-fd675.csv",

    "January_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2020/08/Monthly-AE-January-2020-revised-220720-er231.csv",

    "February_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2020/08/Monthly-AE-February-2020-revised-280720-df123.csv",

    "March_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2020/08/Monthly-AE-March-2020-revised-220720-ce435.csv",

    "April_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/April-2020-revised-260421-abc123.csv",
    "May_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/May-2020-revised-260421-de345.csv",
    "June_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/June-2020-revised-260421-df453.csv",
    "July_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/July-2020-revised-270421-cd305.csv",
    "August_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/August-2020-revised-270421-gh920.csv",
    "September_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/September-2020-revised-270421-jh930.csv",
    "October_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/October-2020-revised-270421-dr302.csv",
    "November_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/November-2020-revised-270421-fr452.csv",
    "December_2020.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/December-2020-revised-270421-fd675.csv",
    "January_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/January-2021-revised-280421-er231.csv",
    "February_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/February-2021-revised-280421-df123.csv",
    "March_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2021/05/March-2021-revised-280421-ce435.csv",
    "April_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/April-2021-revised-120522-ABC456.csv",
    "May_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/May-2021-revised-120522-DEF678.csv",
    "June_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/June-2021-revised-120522-GHI999.csv",
    "July_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/July-2021-revised-120522-CBA304.csv",
    "August_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/August-2021-revised-120522-CCC324.csv",
    "September_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/September-2021-revised-120522-TSU879.csv",
    "October_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/October-2021-revised-120522-aaa111.csv",
    "November_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/November-2021-revised-120522-CDE131.csv",
    "December_2021.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/December-2021-revised-120522-abc323.csv",
    "January_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/January-2022-revised-120522-bbb333.csv",
    "February_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/February-2022-revised-120522-cag124.csv",
    "March_2022.csv": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2022/05/March-2022-revised-120522-cab316.csv",
}

# Create the folder if it does not exist
DATA_FOLDER.mkdir(parents=True, exist_ok=True)

# Download each file
for filename, url in DOWNLOADS.items():

    file_path = DATA_FOLDER / filename

    # Skip files already downloaded
    if file_path.exists():
        print(f"Already exists: {filename}")
        continue

    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()

        # Check that the response looks like CSV data
        if not response.content.lstrip(b"\xef\xbb\xbf").startswith(b"Period,"):
            print("Status code:", response.status_code)
            print("Content type:", response.headers.get("Content-Type"))
            print("First 300 characters:")
            print(response.text[:300])
            print(f"Unexpected file content: {filename}")
            continue

        # Save the original file
        file_path.write_bytes(response.content)

        print(f"Downloaded: {filename}")
        print(f"Size: {len(response.content):,} bytes")

    except requests.RequestException as error:
        print(f"Download failed: {filename}")
        print("Reason:", error)

print("\nDownload process completed.")
