import requests

url = "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2015/08/September-2015-AE-by-provider-MyuJm.xls"

response = requests.get(url, timeout=30)

print("Status code:", response.status_code)
print("File size:", len(response.content), "bytes")
print("Content type:", response.headers.get("Content-Type"))
