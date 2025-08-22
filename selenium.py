import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(level=logging.INFO)

def create_selenium_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-extensions")
    options.page_load_strategy = "eager"
    return webdriver.Chrome(options=options)

def selenium_extraction(url, wait_time=10):
    driver = create_selenium_driver()
    try:
        driver.get(url)
        WebDriverWait(driver, wait_time).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        text = driver.find_element(By.TAG_NAME, "body").text
        logging.info(f"Selenium extracted: {text[:200]}...")
        return text
    except Exception as e:
        logging.error(f"Selenium failed: {e}")
        return None
    finally:
        driver.quit()

url = "https://www../"
data_selenium = selenium_extraction(url)
