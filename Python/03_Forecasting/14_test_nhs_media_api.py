import requests

url = "https://www.england.nhs.uk/wp-json/wp/v2/media"

params = {
    "search": "A&E",
    "per_page": 10
}

response = requests.get(url, params=params, timeout=30)

print("Status:", response.status_code)

if response.status_code == 200:
    results = response.json()

    for item in results:
        print("\nTitle:", item.get("title", {}).get("rendered"))
        print("File:", item.get("source_url"))
else:
    print(response.text[:500])