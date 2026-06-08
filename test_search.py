import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("PROSPEO_API_KEY")

url = "https://api.prospeo.io/search-person"

headers = {
    "X-KEY": API_KEY,
    "Content-Type": "application/json"
}

payload = {
    "page": 1,
    "filters": {
        "company": {
            "websites": {
                "include": ["brevo.com"]
            }
        }
    }
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print(response.status_code)
print(response.json())