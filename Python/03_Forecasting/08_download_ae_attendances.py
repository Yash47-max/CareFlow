from pathlib import Path
import requests

# Save the dataset in the existing NHS raw-data folder
DATA_FOLDER = Path(__file__).resolve().parents[2] / "Data" / "Raw" / "NHS_England_AE"
DATA_FOLDER.mkdir(parents=True, exist_ok=True)

URL = (
    "https://raw.githubusercontent.com/"
    "nhs-r-community/NHSRdatasets/main/data/ae_attendances.rda"
)

FILE_PATH = DATA_FOLDER / "ae_attendances.rda"

response = requests.get(URL, timeout=60)
response.raise_for_status()

FILE_PATH.write_bytes(response.content)

print("Download successful")
print("File:", FILE_PATH)
print("Size:", round(FILE_PATH.stat().st_size / 1024, 2), "KB")