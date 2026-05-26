import os
from pathlib import Path
from dotenv import load_dotenv

# Ensure environment variables are loaded
load_dotenv()

# --- DIRECTORIES ---
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FOLDER = BASE_DIR / "output"
SCREENSHOT_FOLDER = BASE_DIR / "screenshots"
LOG_FOLDER = BASE_DIR / "logs"

# --- URLS ---
BASE_URL = "https://www.saucedemo.com/"
INVENTORY_URL = "https://www.saucedemo.com/inventory.html"

# --- SELECTORS ---
USERNAME_SELECTOR = "input#user-name"
PASSWORD_SELECTOR = "input#password"
LOGIN_BUTTON = "input#login-button"
# Target the element explicitly using its unique data-test attribute
TARGET_DIV_SELECTOR = 'div[data-test="inventory-container"]'
TABLE_SELECTOR = "div.inventory_item"

# --- CREDENTIALS (Fixing the Windows Namespace Conflict) ---
# This pulls SAUCE_USERNAME instead of your computer profile name
TARGET_USERNAME = os.getenv("SAUCE_USERNAME", "standard_user")
TARGET_PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")

# --- APP SETTINGS ---
TIMEOUT = 10000
RETRY_COUNT = 3
EXCEL_FILENAME_PREFIX = "saucedemo_inventory"
CDP_URL = "http://localhost:9222"