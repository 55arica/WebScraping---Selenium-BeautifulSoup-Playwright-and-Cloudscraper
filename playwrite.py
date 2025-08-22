import asyncio
from playwright.async_api import async_playwright
import logging

logging.basicConfig(level=logging.INFO)

async def create_playwright_browser():
    playwright = await async_playwright().start()
    browser = await playwright.chromium.launch(headless=True)
    return playwright, browser

async def playwright_extraction(url):
    playwright, browser = await create_playwright_browser()
    try:
        page = await browser.new_page()
        await page.goto(url)
        text = await page.text_content("body")
        logging.info(f"Playwright extracted: {text[:200]}...")
        return text
    except Exception as e:
        logging.error(f"Playwright failed: {e}")
        return None
    finally:
        await browser.close()
        await playwright.stop()

data_playwright = asyncio.run(playwright_extraction(url))
