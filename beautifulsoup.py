import requests
from bs4 import BeautifulSoup
import logging

logging.basicConfig(level=logging.INFO)

def create_requests_session():
    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0"})
    return session

def bs4_extraction(url):
    session = create_requests_session()
    try:
        response = session.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text(separator=" ", strip=True)
        logging.info(f"BeautifulSoup extracted: {text[:200]}...")
        return text
    except Exception as e:
        logging.error(f"BeautifulSoup failed: {e}")
        return None

data_bs4 = bs4_extraction(url)
