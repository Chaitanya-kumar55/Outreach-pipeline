import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("PROSPEO_API_KEY")

headers = {
    "X-KEY": API_KEY,
    "Content-Type": "application/json"
}

# SEARCH
search_url = "https://api.prospeo.io/search-person"

search_payload = {
    "page": 1,
    "filters": {
        "company": {
            "websites": {
                "include": ["brevo.com"]
            }
        }
    }
}

search_response = requests.post(
    search_url,
    headers=headers,
    json=search_payload
)

search_data = search_response.json()

person_id = search_data["results"][0]["person"]["person_id"]

print("Person ID:", person_id)

# ENRICH
enrich_url = "https://api.prospeo.io/enrich-person"

enrich_payload = {
    "data": {
        "person_id": person_id
    }
}

enrich_response = requests.post(
    enrich_url,
    headers=headers,
    json=enrich_payload
)

enrich_data = enrich_response.json()

print("Name:", enrich_data["person"]["full_name"])
print("Email:", enrich_data["person"]["email"]["email"])