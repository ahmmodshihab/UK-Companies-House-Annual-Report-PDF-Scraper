from playwright.sync_api import sync_playwright
import pandas as pd
import time

def scrape_lse():
    with sync_playwright() as p:
        # Browser launch (headless=False dile apni dekhte parben ki hoche)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Site-e jaoa
        print("Page load hoche...")
        page.goto("https://www.londonstockexchange.com/indices/ftse-100/constituents/table?page=1", wait_until="networkidle")
        
        # Jodi Cookie consent ba popup ashe seta handle kora (dorkar hole)
        try:
            page.click("#ccc-notify-accept", timeout=5000) # Cookie accept button
        except:
            pass

        # Table load honyar jonno opekka
        page.wait_for_selector('table')
        
        # Row gulo extract kora
        # LSE table-e 'Name' thake prothom diker ekta column-e
        rows = page.locator("table tbody tr").all()
        
        company_data = []
        for row in rows:
            # Sudhu 'Name' column-er text nite (apnar screenshot onujayi 2nd column)
            name = row.locator("td:nth-child(2)").inner_text()
            company_data.append(name.strip())
            
        browser.close()
        
        # CSV-te save kora
        df = pd.DataFrame(company_data, columns=['Company Name'])
        df.to_csv('lse_ftse_100.csv', index=False)
        print(f"Success! {len(company_data)} ti company-er naam save hoyeche.")

if __name__ == "__main__":
    scrape_lse()