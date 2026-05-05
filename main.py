import requests
import pandas as pd
import time
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API key from environment variable
API_KEY= os.getenv("api_key")


# loading company list
companies = pd.read_csv("company_list/companies.csv")

# Output folder 
os.makedirs("pdf_downloads", exist_ok=True)

# Failed companies track list
failed = []

def get_company_number(name):
    response = requests.get(
        "https://api.company-information.service.gov.uk/search/companies",
        params={"q": name, "items_per_page": 1},
        auth=(API_KEY, "")
    )
    items = response.json().get("items", [])
    if items:
        return items[0]["company_number"], items[0]["title"]
    return None, None

def get_latest_accounts(company_number):
    response = requests.get(
        f"https://api.company-information.service.gov.uk/company/{company_number}/filing-history",
        params={"category": "accounts", "items_per_page": 1},
        auth=(API_KEY, "")
    )
    items = response.json().get("items", [])
    if items:
        return items[0].get("links", {}).get("document_metadata")
    return None

def download_pdf(doc_url, filename):
    doc = requests.get(doc_url, auth=(API_KEY, ""))
    pdf_link = doc.json().get("links", {}).get("document")
    if not pdf_link:
        return False
    
    pdf = requests.get(
        pdf_link,
        auth=(API_KEY, ""),
        headers={"Accept": "application/pdf"}
    )
    
    if pdf.status_code == 200:
        with open(f"pdf_downloads/{filename}.pdf", "wb") as f:
            f.write(pdf.content)
        return True
    return False

# Main loop
for index, row in companies.iterrows():
    name = row["company_name"]
    print(f"Processing {index+1}: {name}")
    
    try:
        company_number, official_name = get_company_number(name)
        
        if not company_number:
            print(f"  Not found: {name}")
            failed.append(name)
            continue
        
        doc_url = get_latest_accounts(company_number)
        
        if not doc_url:
            print(f"   No accounts found: {name}")
            failed.append(name)
            continue
        
        success = download_pdf(doc_url, company_number)
        
        if success:
            print(f"   Downloaded: {official_name}")
        else:
            print(f"   PDF failed: {name}")
            failed.append(name)
            
    except Exception as e:
        print(f"   Error: {name} — {e}")
        failed.append(name)
    
    # API rate limit 
    time.sleep(0.5)

# Failed list save 
if failed:
    pd.DataFrame({"failed": failed}).to_csv("company_list/failed_companies.csv", index=False)
    print(f"\n{len(failed)} companies failed — saved to failed_companies.csv")

print("\nDone!")