import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("PROSPEO_API_KEY")

url = "https://api.prospeo.io/enrich-person"

headers = {
    "X-KEY": API_KEY,
    "Content-Type": "application/json"
}

# Replace with a real person_id from your search output
person_id = "XXXXXXX"

payload = {
    "only_verified_email": True,
    "data": {
        "person_id": person_id
    }
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print(response.status_code)
print(response.json())