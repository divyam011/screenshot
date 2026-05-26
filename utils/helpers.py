import time
from functools import wraps
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
from config import SCREENSHOT_FOLDER, TIMEOUT
from utils.logger import setup_logger

logger = setup_logger("helpers")
SCREENSHOT_FOLDER.mkdir(exist_ok=True)

def retry(retries=3, delay=2):
    """Decorator to retry functions that might fail due to network/DOM issues."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    logger.warning(f"Attempt {attempt}/{retries} failed for {func.__name__}: {str(e)}")
                    if attempt == retries:
                        logger.error(f"All {retries} attempts failed for {func.__name__}")
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(retries=3)
def safe_click(page: Page, selector: str, timeout: int = TIMEOUT):
    """Waits for an element to be visible before clicking."""
    logger.info(f"Attempting to click selector: {selector}")
    page.wait_for_selector(selector, state="visible", timeout=timeout)
    page.click(selector)
    logger.info(f"Successfully clicked: {selector}")

def take_screenshot(page: Page, filename_prefix: str, selector: str = None):
    """Takes a full page or element-specific screenshot with timestamping."""
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"{filename_prefix}_{timestamp}.png"
    filepath = SCREENSHOT_FOLDER / filename
    
    try:
        if selector:
            logger.info(f"Taking screenshot of element: {selector}")
            page.locator(selector).screenshot(path=str(filepath))
        else:
            logger.info("Taking full page screenshot.")
            page.screenshot(path=str(filepath), full_page=True)
        logger.info(f"Screenshot saved locally to {filepath}")
    except Exception as e:
        logger.error(f"Failed to take screenshot: {e}")