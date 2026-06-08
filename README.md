# Outreach Automation Pipeline

## Overview

This project automates B2B outreach by:

1. Accepting a company domain as input
2. Finding contacts using Prospeo
3. Enriching contacts with verified emails
4. Displaying a confirmation step before outreach
5. Sending personalized emails using Brevo

## Tech Stack

* Python
* Prospeo API
* Brevo API
* Requests
* python-dotenv

## Setup

Install dependencies:

pip install -r requirements.txt

Create a .env file:

PROSPEO_API_KEY=your_key

BREVO_API_KEY=your_key

SENDER_EMAIL=your_verified_sender

SENDER_NAME=Your Name

## Run

python main.py

Enter a company domain when prompted.

## Features

* Contact discovery
* Email enrichment
* Safety confirmation before sending
* Automated outreach
* Modular API integration
