import logging
import sys
from logging.handlers import RotatingFileHandler
from datetime import datetime
from config import LOG_FOLDER

# Ensure local log folder exists
LOG_FOLDER.mkdir(exist_ok=True)

def setup_logger(name="scraper"):
    """Configures and returns a robust logger for console and file output."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if logger.hasHandlers():
        return logger

    timestamp = datetime.now().strftime("%Y%m%d")
    log_file = LOG_FOLDER / f"scraper_{timestamp}.log"

    # Rotating file handler (Max 5MB per file, keep 5 backups)
    file_handler = RotatingFileHandler(log_file, maxBytes=5*1024*1024, backupCount=5)
    file_handler.setLevel(logging.DEBUG)

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)

    # Formatting
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger