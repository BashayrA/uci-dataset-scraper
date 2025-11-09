## 🧠 UCI Dataset Scraper
A Playwright-based scraper for exploring machine learning datasets from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/datasets). This script automates dataset discovery based on specific criteria — helping you filter out large, feature-rich datasets for deeper analysis or experimentation. I needed to find the best datasets from the Repository that matched my ML course requirements. Instead of manually checking each one (which sounded exhausting), I built a scraper to do the work for me 😎

## ✨ What It Does

1. Navigates to the UCI datasets page

2. Simulates human-like behavior (mouse movement, scrolling)

3. Selects 25 datasets per page for easier pagination

4. Filters datasets based on: Instances ≥ 100, Features ≥ 50,000

5. Extracts dataset names and URLs

6. Saves results to a JSON file (MLdatasets.json) without duplicates

## 📁 File Structure
1. main() — main tasks or steps for scraping

2. get_url() — handles URL extraction and JSON file reading/writting

3. simulate_mouse_movement() and simulate_scrolling() — optional helpers to reduce bot detection

4. log_event() — simple logging for progress tracking

5. get_requirements() — parses numeric values from metadata

## ⚠️ A Few Notes
Feel free to use any part of the script to avoid doing your tasks just as I did but keep in mind:

🔺Some parts of the script are hardcoded to the UCI website:

🔺HTML element classes

🔺Page paths

🔺Log messages

🔺I added CAPTCHA detection and human movement simulation for practice — UCI doesn’t actually block bots (at least not aggressively).

## 📦 Output Format

Results are saved to MLdatasets.json like this:
```json
[
  {
    "name": "Iris",
    "url": "https://archive.ics.uci.edu/dataset/53/iris"
  }
]
```