from playwright.sync_api import sync_playwright
import pandas as pd
import time

def scrape_lse_with_pagination(total_pages=5):
    all_company_names = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True) # Browser background-e cholbe
        context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        page = context.new_page()
        
        for i in range(1, total_pages + 1):
            url = f"https://www.londonstockexchange.com/indices/ftse-100/constituents/table?page={i}"
            print(f"Scraping Page {i}...")
            
            try:
                # Page-e jaoa ebong network idle honyar opekka kora
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                
                # Table load honyar jonno opekka
                page.wait_for_selector('table tbody tr', timeout=10000)
                
                # Name column (2nd column) theke data extract kora
                # 'td:nth-child(2)' column-ti holo Company Name
                names = page.locator("table tbody tr td:nth-child(2)").all_inner_texts()
                
                # List-e add kora
                all_company_names.extend([name.strip() for name in names])
                
                print(f"Page {i}-e {len(names)} ti company paoya geche.")
                
                # Site-er upore pressure komate ektu opekka kora
                time.sleep(2) 
                
            except Exception as e:
                print(f"Page {i}-te problem hoyeche: {e}")
                break
                
        browser.close()
        
    # Dataframe toiri ebong CSV-te save
    if all_company_names:
        df = pd.DataFrame(all_company_names, columns=['company_name'])
        df.to_csv('ftse100_all_pages.csv', index=False)
        print(f"\nMot {len(all_company_names)} ti company save kora hoyeche 'ftse100_all_pages.csv' file-e.")
    else:
        print("Kono data paoya jayni.")

if __name__ == "__main__":
    # FTSE 100-er jonno sadharonoto 5-6 ta page thake (proti page-e 20 ta kore)
    scrape_lse_with_pagination(total_pages=5)