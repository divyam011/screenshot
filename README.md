# Windows Desktop Web Automation Engine (SauceDemo Dashboard Scraper)

A production-ready, self-contained Python web automation project utilizing **Playwright's CDP (Chrome DevTools Protocol) connection layer**. This architecture attaches to a live, running instance of Microsoft Edge, handles conditional login flows dynamically, isolates and screenshots targeted UI elements based on text matching, and outputs an integrated audit report inside Excel.

---

# 🧠 Project Overview

This is a self-contained digital assistant built for Windows that behaves like a human operator to automatically collect data from the web.

Instead of launching a hidden automation browser that websites can easily detect and block, the engine uses a smart **remote-control architecture** powered by Playwright CDP. It connects directly to a normal, visible Microsoft Edge browser window already running on your machine.

Once connected, the automation engine performs three major tasks automatically:

---

## 🔐 Smart Security Bypass

The engine first checks whether the target website requires authentication.

- If you are already logged in, the workflow continues instantly.
- If authentication is required, the program securely loads credentials from the `.env` file and performs the login automatically.

This allows the automation to work smoothly even across session-aware websites.

---

## 📸 Visual Snapshotting

You can specify any product name inside `config.py`.

Example:

```python
TARGET_PRODUCT_NAME = "Sauce Labs Backpack"
```

The engine will:

1. Scan the page dynamically
2. Locate the matching product card
3. Isolate the exact UI component
4. Capture a tightly cropped verification screenshot

The screenshot focuses only on the matched element instead of the entire webpage.

---

## 📊 Excel Report Generation

The automation extracts:

- Product names
- Prices
- Descriptions
- Inventory data

It then generates a structured Excel report and embeds the captured screenshot directly beside the associated data rows for visual verification and auditing.

---

## 📂 Project Architecture Visual Layout

```text
automation_project/
│
├── .venv/                  # Local isolated Python environment
├── .vscode/
│   └── settings.json       # Configures VS Code to use local .venv interpreter
│
├── utils/
│   ├── __init__.py
│   ├── logger.py           # Production-grade rotating file logger
│   ├── helpers.py          # Dynamic element screenshotting & click logic
│   └── excel_handler.py    # openpyxl engine to embed text + images in Excel
│
├── output/                 # Destination for generated Excel reports (.xlsx)
├── screenshots/            # Destination for cropped element images (.png)
├── logs/                   # Tracking logs (.log)
├── edge_profile/           # Isolated Edge browser storage (cache, cookies, profile)
│
├── config.py               # Central management for selectors, URLs, and target variables
├── scraper.py              # Main execution runtime engine
├── requirements.txt        # Third-party python dependencies
├── .env                    # Secure local environment credentials wrapper
├── start_edge.bat          # Command script to spin up debugging browser
└── run_scraper.bat         # Command script to execute the Python runtime
```

---

# 🛠️ Step 1: Initial Setup (One-Time Only)

Before running the code, configure your local virtual environment and install all required dependencies.

Open your VS Code terminal inside the project root folder and run the following commands:

```bat
:: 1. Initialize the local virtual environment wrapper
python -m venv .venv

:: 2. Activate the virtual environment locally
call .venv\Scripts\activate

:: 3. Pull required data engines and library packages
pip install -r requirements.txt

:: 4. Download local Playwright browser drivers
playwright install chromium
```

---

# ⚙️ Step 2: What Data to Supply & Where

To make the automation run successfully on your chosen target, configure the following files.

---

## 1. Supply Credentials in `.env`

Create or open the `.env` file in the project root and provide the platform login credentials.

> Note: Custom environment variable keys are intentionally used to avoid Windows system variable conflicts.

```env
SAUCE_USERNAME=standard_user
SAUCE_PASSWORD=secret_sauce
```

---

## 2. Choose Your Scraping Target in `config.py`

Open `config.py` and change the product card target the automation should dynamically locate, isolate, and screenshot.

```python
# CHANGE THIS VALUE TO CHOOSE ANY PRODUCT ON THE PAGE DYNAMICALLY
TARGET_PRODUCT_NAME = "Sauce Labs Backpack"

# Other examples you can supply to test the dynamic search capability:
# TARGET_PRODUCT_NAME = "Sauce Labs Bike Light"
# TARGET_PRODUCT_NAME = "Sauce Labs Bolt T-Shirt"
```

---

# 🚀 Step 3: Execution Workflow (How to Run)

Because this engine attaches directly to a live Chromium-based browser session, execute the scripts in the following exact order.

---

## 📑 Part A: Launch the Listening Browser

Double-click the file:

```text
start_edge.bat
```

A clean Microsoft Edge instance will launch in remote debugging mode (listening on port `9222`).

### Important

Leave this browser window open while the automation is running.

You may:

- Manually log in for MFA-protected production environments
- Allow the script to handle standard username/password login flows automatically

---

## 📑 Part B: Execute the Scraper Engine

With the Edge browser still open, double-click:

```text
run_scraper.bat
```

The automation runtime will:

1. Activate the local `.venv`
2. Load all configuration values
3. Attach to the running Edge browser
4. Execute scraping and screenshot workflows
5. Generate logs, screenshots, and Excel reports

After completion, the terminal will display a success message and wait for a key press before closing.

---

# 📊 Step 4: Verification of Outputs

After successful execution, verify the generated artifacts inside the project directories.

---

## `logs/`

Contains detailed runtime log files with:

- Execution timestamps
- Browser actions
- Exception traces
- Timeout diagnostics
- Automation state tracking

---

## `screenshots/`

Contains tightly cropped `.png` screenshots focused exclusively on the dynamically matched product card.

Example:

```text
element_sauce_labs_backpack_YYYYMMDD_HHMMSS.png
```

---

## `output/`

Contains generated Excel audit reports.

Example:

```text
saucedemo_inventory_YYYYMMDD_HHMMSS.xlsx
```

The Excel report includes:

- Scraped inventory/catalogue data
- Structured tabular metrics
- Embedded UI verification screenshots
- Timestamped execution evidence

---

# ✅ Core Technology Stack

- **Python**
- **Playwright**
- **Chrome DevTools Protocol (CDP)**
- **Microsoft Edge Remote Debugging**
- **openpyxl**
- **dotenv**
- **VS Code**
- **Windows Batch Automation**

---

# ✅ Key Features

- CDP attachment to a live Edge browser session
- Dynamic conditional login handling
- Element targeting by visible text matching
- Cropped component-level screenshots
- Embedded Excel image reporting
- Structured logging and diagnostics
- Isolated browser profile management
- Environment-based credential handling
- Human-like visible browser automation flow
- Self-contained Windows automation architecture

---