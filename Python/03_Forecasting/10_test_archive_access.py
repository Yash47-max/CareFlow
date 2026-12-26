import requests

urls = {
    "April_2019.csv": (
        "https://www.england.nhs.uk/statistics/wp-content/"
        "uploads/sites/2/2020/08/"
        "Monthly-AE-April-2019-revised-220720-ab123.csv"
    ),
    "May_2019.csv": (
        "https://www.england.nhs.uk/statistics/wp-content/"
        "uploads/sites/2/2020/08/"
        "Monthly-AE-May-2019-revised-220720-de345.csv"
    )
}

for filename, url in urls.items():
    response = requests.get(url, timeout=30)

    print(f"\nFile: {filename}")
    print("Status code:", response.status_code)
    print("Content length:", len(response.content))
    print("Content type:", response.headers.get("Content-Type"))
    print("First 100 bytes:", response.content[:100])