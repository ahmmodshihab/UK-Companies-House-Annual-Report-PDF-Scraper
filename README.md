# 🏛️ UK Companies House — Annual Report PDF Scraper

> Automated pipeline to collect & download annual filings for the UK's **Top 100 LSE-listed companies** directly from the official UK government registry.

![Output](output_sample/image.png)  ![Output](output_sample/image3.png) 


---

## 📌 Overview

This project automates the collection and download of **annual account reports** filed with [Companies House](https://www.gov.uk/government/organisations/companies-house) — the UK government's official company registry — for the **top 100 companies listed on the London Stock Exchange (LSE)**.

The pipeline runs in two distinct phases:

1. **Playwright** scrapes the live LSE website to collect an up-to-date company list
2. The **Companies House REST API** locates each company and downloads their latest PDF annual reports directly from the government portal

---

## 🎯 Use Cases

- 📊 Financial research & competitive analysis of UK blue-chip companies
- 🌱 ESG and governance research requiring official corporate filings
- 🎓 Academic datasets for studying FTSE 100 / LSE-listed entities
- 🔍 Due diligence workflows requiring verified regulatory documents
- 📁 Portfolio monitoring — track filing activity across a company watchlist

---

## Project Report:
[Download Project Report (PDF)](output_sample\UK_Companies_House_Scraper.pdf)

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     PIPELINE OVERVIEW                       │
├──────────┬──────────────────────────────────────────────────┤
│ Phase 1  │  Playwright scrapes LSE → saves companies.csv    │
│ Phase 2  │  Companies House API → resolve company numbers   │
│ Phase 3  │  Filing history API → discover & download PDFs   │
│ Phase 4  │  Error tracking → log failed companies           │
└──────────┴──────────────────────────────────────────────────┘
```

### Phase 1 — LSE Company List Scraping (Playwright)
Launches a headless browser to navigate the London Stock Exchange website, extracts the list of top 100 listed companies with names and tickers, and saves results to a structured CSV file.

### Phase 2 — Company Number Lookup (Companies House API)
For each company name, queries the official Companies House Search API to resolve the exact registered company number and official title used in filings.

### Phase 3 — Annual Report Discovery & Download
Uses the resolved company number to navigate filing history, identifies the most recent annual accounts document, and downloads the PDF to a local output directory.

### Phase 4 — Error Tracking & Retry Logic
Maintains a `failed` list throughout the run. Any company that cannot be resolved or whose PDF fails to download is logged for review.

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Web Scraping | Playwright (Python) | Headless browser for LSE data extraction |
| HTTP Client | Requests | API calls to Companies House REST endpoints |
| Data Processing | Pandas | CSV ingestion and company list management |
| Government API | Companies House API | Official UK API for company lookup & filings |
| File Management | Python os / pathlib | Output directory creation and PDF handling |
| Config & Secrets | python-dotenv (.env) | Secure API key management |

---

## 📁 Project Structure

```
uk-companies-house-scraper/
│
├── main.py                    # Core pipeline — orchestrates all phases
├── company.py                 # Company class & individual report download logic
├── companies_all.py           # Bulk runner for processing entire company list
├── test_api.py                # API connection tests & endpoint validation
│
├── company_list/
│   └── companies.csv          # LSE top 100 company data (scraped via Playwright)
│
|── output_sample
|  └──image.png
│   
|
├── pdf_downloads/             # Output directory — downloaded annual report PDFs
│   ├── 01833679.pdf
│   ├── 06559020.pdf
│   └── ...
│
├── .env                       # API key storage (not committed to version control)
├── .gitignore
└── requirements.txt           # Python dependency manifest
```

---

## ⚙️ Setup & Installation

### Prerequisites

- Python 3.9+
- A valid **Companies House API key** — free registration at [developer.company-information.service.gov.uk](https://developer.company-information.service.gov.uk/)

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/ahmmodshihab/UK-Companies-House-Annual-Report-PDF-Scraper.git
cd UK-Companies-House-Annual-Report-PDF-Scraper

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Install Playwright browsers
playwright install

# 4. Configure your API key
echo "api_key=YOUR_KEY_HERE" > .env

# 5. Run the pipeline
python main.py
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
api_key=your_companies_house_api_key_here
```

> ⚠️ Never commit your `.env` file. It is already listed in `.gitignore`.

---

## 📡 Data Sources & API Endpoints

| Source | Endpoint | Data Extracted |
|--------|----------|----------------|
| London Stock Exchange | `londonstockexchange.com` | Top 100 company names & tickers |
| Companies House Search | `/search/companies?q={name}` | Company number & registered title |
| Filing History API | `/company/{number}/filing-history` | Annual accounts metadata |
| Document Download API | `/document/{id}/content` | PDF binary stream |

---

## ✨ Key Features

- **Live LSE data** — scrapes real-time company list; no hardcoded names
- **Official government source** — uses the same data trusted by banks, law firms, and regulators
- **Resilient error handling** — failed lookups are tracked separately without breaking the run
- **Clean output structure** — PDFs saved with consistent naming under `pdf_downloads/`
- **Secure credentials** — API keys managed via `.env`, never hard-coded

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

> All data collected is publicly available regulatory information published by Companies House under the [Open Government Licence](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

---

*Built with Python · Playwright · Companies House API*