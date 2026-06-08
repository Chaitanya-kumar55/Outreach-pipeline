import requests
import os
from dotenv import load_dotenv

load_dotenv()

PROSPEO_API_KEY = os.getenv("PROSPEO_API_KEY")
BREVO_API_KEY = os.getenv("BREVO_API_KEY")

HEADERS = {
    "X-KEY": PROSPEO_API_KEY,
    "Content-Type": "application/json"
}


def search_people(domain):

    url = "https://api.prospeo.io/search-person"

    payload = {
        "page": 1,
        "filters": {
            "company": {
                "websites": {
                    "include": [domain]
                }
            }
        }
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload
    )

    return response.json()


def enrich_person(person_id):

    url = "https://api.prospeo.io/enrich-person"

    payload = {
        "data": {
            "person_id": person_id
        }
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload
    )

    return response.json()


def send_email(name, email):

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
                "email": email,
                "name": name
            }
        ],
        "subject": "Partnership Opportunity",
        "htmlContent": f"""
        <html>
        <body>
            <h3>Hello {name},</h3>

            <p>
            I came across your profile and wanted to connect.
            I would love to explore potential collaboration opportunities.
            </p>

            <p>
            Looking forward to hearing from you.
            </p>

            <br>
            <p>Regards,<br>Chaitanya</p>
        </body>
        </html>
        """
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    print("Email Sent:", response.status_code)


def main():

    domain = input("Enter company domain: ")

    search_data = search_people(domain)

    contacts = []

    for result in search_data["results"][:5]:

        person_id = result["person"]["person_id"]

        enriched = enrich_person(person_id)

        if enriched.get("error"):
            continue

        email_data = enriched["person"]["email"]

        if email_data["status"] != "VERIFIED":
            continue

        contacts.append({
            "name": enriched["person"]["full_name"],
            "email": email_data["email"]
        })

    print("\nFound Contacts:\n")

    for c in contacts:
        print(c["name"], "-", c["email"])

    confirm = input(
        "\nSend emails to these contacts? (yes/no): "
    )

    if confirm.lower() != "yes":
        print("Cancelled.")
        return

    for contact in contacts:
        send_email(
            contact["name"],
            contact["email"]
        )

    print("\nDone!")


if __name__ == "__main__":
    main()