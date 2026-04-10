import asyncio
from playwright.async_api import async_playwright
import uuid
import os

async def runner_ghost_layer(target_url: str):
    """
    Simulates a human researcher browsing the site.
    Captures screenshots and discovers hidden SPA routes.
    """
    async with async_playwright() as p:
        # Launching with a specific User-Agent to look like a standard Windows Chrome user
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={'width': 1280, 'height': 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        print(f"[Ghost] Navigation started: {target_url}")
        
        try:
            # Human-like wait and jitter
            await page.goto(target_url, wait_until="networkidle", timeout=30000)
            await asyncio.sleep(2) 
            
            # Extracting all discovered links
            links = await page.evaluate("""() => {
                return Array.from(document.querySelectorAll('a'))
                    .map(a => a.href)
                    .filter(href => href.startsWith('http'));
            }""")

            # Capturing the visual evidence for the AI
            os.makedirs("static/screenshots", exist_ok=True)
            screenshot_path = f"static/screenshots/{uuid.uuid4().hex}.png"
            await page.screenshot(path=screenshot_path, full_page=True)
            
            await browser.close()
            return list(set(links)) # Returns unique links only
            
        except Exception as e:
            print(f"[Ghost] Error during crawl: {e}")
            await browser.close()
            return []