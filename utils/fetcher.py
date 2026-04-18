from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

def fetch_page_text(url):
    """
    Fetches the HTML content of a URL using a headless browser.
    Waits for JavaScript to render, then returns clean, lowercase text.
    """
    # INTERCEPT FOR SAMPLE DATA
    if url == "LOCAL_SAMPLE_DATA":
        print("Fetching data from: Local Sample Data")
        return "TechCorp is announcing a mass hiring event for its new office in Bangalore. We are looking for bilingual professionals fluent in Hindi and Tamil for our pan-india operations."

    print(f"Fetching data from: {url} (Using Playwright)")
    
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36")
            
            page.goto(url, wait_until="networkidle", timeout=30000)
            
            # --- THE NEW SCROLL TRICK ---
            # Scroll to the bottom of the page to trigger 'Lazy Loading' jobs
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(2000) # Wait 2 seconds for the new jobs to pop up
            # ----------------------------

            html_content = page.content()
            browser.close()
            
            soup = BeautifulSoup(html_content, "html.parser")
            text = soup.get_text(separator=' ', strip=True).lower()
            
            return text
            
    except Exception as e:
        print(f"    --> [PLAYWRIGHT ERROR] Failed to fetch. Error: {e}")
        return None