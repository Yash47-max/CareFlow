import requests

url = "https://www.england.nhs.uk/wp-json/wp/v2/search"

params = {
    "search": "A&E Attendances and Emergency Admissions 2015-16",
    "per_page": 20
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

results = response.json()

print("Results found:", len(results))

for item in results:
    print("\nTitle:", item.get("title"))
    print("URL:", item.get("url"))
    print("Type:", item.get("type"))
    print("ID:", item.get("id"))