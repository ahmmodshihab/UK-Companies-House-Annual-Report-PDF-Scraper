import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API key from environment variable
API_KEY= os.getenv("api_key")

# Unilever search করো
response = requests.get(
    "https://api.company-information.service.gov.uk/search/companies",
    params={"q": "Unilever", "items_per_page": 5},
    auth=(API_KEY, "")
)

#print(response.json())

data = response.json()
for company in data["items"]:
    print(company["title"], "→", company["company_number"])


company_number = "00041424"  # Unilever এর number

filings = requests.get(
    f"https://api.company-information.service.gov.uk/company/{company_number}/filing-history",
    params={"category": "accounts", "items_per_page": 1},
    auth=(API_KEY, "")
)

#print(filings.json())


items = filings.json()["items"]
latest = items[0]
doc_url = latest["links"]["document_metadata"]

# Document metadata থেকে PDF link আনো
doc = requests.get(
    doc_url,
    auth=(API_KEY, "")
)

pdf_link = doc.json()["links"]["document"]

# PDF download
pdf = requests.get(
    pdf_link,
    auth=(API_KEY, ""),
    headers={"Accept": "application/pdf"}
)

with open("unilever_accounts.pdf", "wb") as f:
    f.write(pdf.content)

print("PDF downloaded!")