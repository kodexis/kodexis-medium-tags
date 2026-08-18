import os
import requests

API_URL = "https://api.kodexis.com/medium/tags"

API_KEY = os.getenv("KODEXIS_API_KEY")

headers = {}

if API_KEY:
    headers["X-API-Key"] = API_KEY

response = requests.get(
    API_URL,
    headers=headers,
    timeout=30,
)

response.raise_for_status()

data = response.json()

print(data)
