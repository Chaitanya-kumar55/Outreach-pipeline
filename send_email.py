import requests
import os
from dotenv import load_dotenv

load_dotenv()

BREVO_API_KEY = os.getenv("BREVO_API_KEY")

url = "https://api.brevo.com/v3/smtp/email"

headers = {
    "accept": "application/json",
    "api-key": BREVO_API_KEY,
    "content-type": "application/json"
}

payload = {
    "sender": {
        "name": os.getenv("SENDER_NAME"),
        "email": os.getenv("SENDER_EMAIL")
    },
    "to": [
        {
            "email": os.getenv("SENDER_EMAIL")
        }
    ],
    "subject": "Brevo API Test",
    "htmlContent": """
    <html>
      <body>
        <h2>Hello Chaitanya!</h2>
        <p>Your Brevo integration is working successfully.</p>
      </body>
    </html>
    """
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print(response.status_code)
print(response.text)