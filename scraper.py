import os
import sys
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright, Error as PlaywrightError

# Local Imports
from config import (
    BASE_URL, INVENTORY_URL, USERNAME_SELECTOR, PASSWORD_SELECTOR, 
    LOGIN_BUTTON, TARGET_DIV_SELECTOR, TIMEOUT, EXCEL_FILENAME_PREFIX, CDP_URL
)
from utils.logger import setup_logger
from utils.helpers import safe_click, take_screenshot, retry
from utils.excel_handler import export_to_excel_with_image

load_dotenv()
logger = setup_logger("sauce_scraper")

def handle_conditional_login(page):
    """
    Handles the gateway logic. Attempts to go straight to the inventory page.
    If redirected to the login landing page, it automatically logs in.
    """
    from config import TARGET_USERNAME, TARGET_PASSWORD
    
    logger.info(f"Attempting to navigate directly to: {INVENTORY_URL}")
    page.goto(INVENTORY_URL, timeout=TIMEOUT)
    page.wait_for_load_state("networkidle")

    # Check if we got kicked back to the login page
    if page.locator(USERNAME_SELECTOR).is_visible():
        logger.warning("Detected login gateway redirection. Proceeding with authentication...")
        
        if not TARGET_USERNAME or not TARGET_PASSWORD:
            raise ValueError("Credentials missing! Please verify your .env file keys match SAUCE_USERNAME.")

        # Fill out forms using our custom config variables
        page.fill(USERNAME_SELECTOR, TARGET_USERNAME)
        page.fill(PASSWORD_SELECTOR, TARGET_PASSWORD)
        logger.info(f"Injecting credential asset for user: {TARGET_USERNAME}")
        
        page.click(LOGIN_BUTTON)
        
        # Wait for successful navigation post-login
        page.wait_for_url(INVENTORY_URL, timeout=TIMEOUT)
        logger.info("Successfully authenticated and passed the gateway.")
    else:
        logger.info("Already authenticated or deep-link allowed direct entry. Skipping login step.")

def extract_inventory_cards(page):
    """Extracts data from the inventory grid items to generate an Excel report."""
    logger.info("Extracting inventory item details from the page...")
    items = page.locator("div.inventory_item").all()
    
    extracted_data = []
    for item in items:
        name = item.locator("div.inventory_item_name").inner_text()
        desc = item.locator("div.inventory_item_desc").inner_text()
        price = item.locator("div.inventory_item_price").inner_text()
        
        extracted_data.append({
            "Item Name": name,
            "Description": desc,
            "Price": price
        })
    return extracted_data

def main():
    logger.info("Starting SauceDemo Validation Engine...")
    
    with sync_playwright() as p:
        try:
            logger.info(f"Connecting to Edge via CDP at {CDP_URL}...")
            browser = p.chromium.connect_over_cdp(CDP_URL)
            context = browser.contexts[0]
            page = context.pages[0] if context.pages else context.new_page()
            
            # Execute conditional landing/login workflow
            handle_conditional_login(page)
            
            # Wait for the explicit target div to render completely
            logger.info(f"Waiting for target container: {TARGET_DIV_SELECTOR}")
            page.wait_for_selector(TARGET_DIV_SELECTOR, state="visible", timeout=TIMEOUT)
            
           # --- CRITICAL RE-ROUTE: Track the saved screenshot path ---
            # Update utils/helpers.py take_screenshot slightly if you want it to explicitly return path,
            # Or construct the deterministic path locally:
            import time
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            screenshot_filename = f"element_inventory_container_{timestamp}.png"
            from config import SCREENSHOT_FOLDER
            local_screenshot_path = SCREENSHOT_FOLDER / screenshot_filename
            
            logger.info("Target container verified. Capturing element screenshot...")
            page.locator(TARGET_DIV_SELECTOR).screenshot(path=str(local_screenshot_path))
            logger.info(f"Screenshot written locally to disk at {local_screenshot_path}")
            
            # Extract data matrix
            data = extract_inventory_cards(page)
            
            # Compile integrated report
            if data:
                export_to_excel_with_image(data, image_path=str(local_screenshot_path), prefix=EXCEL_FILENAME_PREFIX)
            else:
                logger.warning("No data extracted to export.")

            logger.info("Workflow completed smoothly.")

        except PlaywrightError as pe:
            logger.error(f"Playwright automation caught an exception: {pe}")
            if 'page' in locals():
                take_screenshot(page, "failure_state")
        except Exception as e:
            logger.error(f"System Failure: {e}", exc_info=True)
            if 'page' in locals():
                take_screenshot(page, "failure_critical")
        finally:
            logger.info("Job finished. Closing CDP sync bridge.")
            if 'browser' in locals():
                browser.close()

if __name__ == "__main__":
    main()