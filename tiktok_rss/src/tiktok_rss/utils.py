import os
from playwright.async_api import async_playwright

async def capture_screenshot(url, output_path):
    """
    Capture a screenshot of a URL using Playwright.
    
    Args:
        url (str): The URL to visit.
        output_path (str): The file path to save the screenshot.
    """
    async with async_playwright() as playwright:
        chromium = playwright.chromium
        browser = await chromium.launch()
        page = await browser.new_page()
        await page.goto(url)
        # Quality and type matching original script
        await page.screenshot(path=output_path, quality=20, type='jpeg')
        await browser.close()
