import cloudscraper
from bs4 import BeautifulSoup
import logging

logging.basicConfig(level=logging.INFO)

def create_cloudscraper():
    return cloudscraper.create_scraper()

def cloudscraper_extraction(url):
    scraper = create_cloudscraper()
    try:
        response = scraper.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text(separator=" ", strip=True)
        logging.info(f"Cloudscraper extracted: {text[:200]}...")
        return text
    except Exception as e:
        logging.error(f"Cloudscraper failed: {e}")
        return None

data_cloudscraper = cloudscraper_extraction(url)
