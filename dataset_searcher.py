from playwright.sync_api import sync_playwright
import time
import random
import os
import json

# massage - print format 
def log_event(message):
    print(f"[LOG] {message}")

# to avoid captcha
def simulate_mouse_movement(page):
    log_event("Simulating mouse movement...")
    for _ in range(5):
        x = random.randint(100, 800)
        y = random.randint(100, 600)
        page.mouse.move(x, y)
        time.sleep(random.uniform(0.2, 0.5))

def simulate_scrolling(page):
    log_event("Simulating scrolling...")
    for _ in range(3):
        scroll_amount = random.randint(200, 600)
        page.evaluate(f"window.scrollBy(0, {scroll_amount})")
        time.sleep(random.uniform(0.5, 1.0))

def get_url(link: str, weburl):
    href = link.get_attribute("href")
    name = link.inner_text().strip()
    full_url = weburl.split('/datasets')[0]+href
    new_entry = {"name": name, "url": full_url}
    # reload the file content if it exists
    if os.path.exists('./MLdatasets.json'):
        with open("MLdatasets.json", "r", encoding="utf-8") as file:
            # if file is interrupted then start with an empty file
            try:
                dataset_urls = json.load(file)
            except:
                dataset_urls = []    
    else:
        dataset_urls = []
    # check if a dataset url already exist to avoid duplicate 
    if not any(d['url'] == new_entry['url'] for d in dataset_urls):
        dataset_urls.append(new_entry)
        with open("MLdatasets.json", "w", encoding="utf-8") as file:
            json.dump(dataset_urls, file, indent=4)
        log_event(f'dataset added to the list: {new_entry}')
 
    return dataset_urls

def get_requirements(text: str) -> int:
    req = text.split()[0]
    if req.endswith('K'):
        req = int(float(req.split('K')[0])) * 1000
    elif req.endswith('M'):
        req = int(float(req.split('M')[0])) * 1000000
    else:
        req = int(req)
    return req    

def main(weburl):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/117 Safari/537.36"
        )
        page = context.new_page()

        # step 1: Go to UCI datasets page
        log_event("Navigating to UCI datasets page...")
        page.goto(weburl)
        page.wait_for_timeout(2000)
        
        simulate_mouse_movement(page)
        simulate_scrolling(page)
        
        current_url = page.url
        
        log_event(f"Current URL: {current_url}")

        # check for CAPTCHA or error
        if "captcha" in current_url or "error" in current_url:
            log_event("⚠️ CAPTCHA or error page detected. Possible bot flag.")
        else:
            log_event("✅ Navigation is successful. Proceeding...")
        
        # select the option with value "25" to show 25 datasets per page 
        page.select_option("select.select", value="25")

        while True:
            # search over datasets cards (the HTML elements that displays dataset's information) in the whole page
            dataset_cards = page.query_selector_all("div.relative.col-span-8")
            for card in dataset_cards:
                spans = card.query_selector_all("span.truncate")
                instances = features = 0
                for span in spans:
                    text = span.inner_text().strip()
                    if "Instances" in text:
                        instances = get_requirements(text)
                    elif "Features" in text:
                        features = get_requirements(text)
                    if instances >= 50000 and features >= 100: 
                        # features and instances met the requirements -> select all <a> tags inside <h2 class="truncate">
                        link = card.query_selector("h2.truncate a")
                        if link:
                            get_url(link, weburl)
                        
                    
            # click the next page button
            next_button = page.query_selector("button[aria-label='Next Page']")
            if next_button and next_button.is_enabled():
                next_button.click()
                # wait for next page to load
                page.wait_for_timeout(2000)
            else:
                log_event('😎 Dataset Search is Finished! Check the text file for URLs!')
                break

if __name__ == "__main__":
    main('https://archive.ics.uci.edu/datasets')