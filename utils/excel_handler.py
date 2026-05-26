import pandas as pd
from datetime import datetime
from openpyxl import Workbook
from openpyxl.drawing.image import Image as OpenpyxlImage
from config import OUTPUT_FOLDER
from utils.logger import setup_logger

logger = setup_logger("excel_handler")
OUTPUT_FOLDER.mkdir(exist_ok=True)

def export_to_excel_with_image(data: list, image_path: str = None, prefix: str = "report"):
    """
    Exports scraped data matrix to an Excel workbook and embeds the 
    captured verification element screenshot directly next to the data.
    """
    if not data:
        logger.warning("No data provided to export.")
        return None
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{prefix}_{timestamp}.xlsx"
    filepath = OUTPUT_FOLDER / filename
    
    try:
        logger.info("Initializing openpyxl engine for workbook generation...")
        wb = Workbook()
        ws = wb.active
        ws.title = "Inventory Audit"

        # 1. Setup Data Headers & Append Rows
        df = pd.DataFrame(data)
        headers = list(df.columns)
        ws.append(headers)
        
        for index, row in df.iterrows():
            ws.append(list(row))
            
        logger.info(f"Appended {len(df)} records of text data to active worksheet.")

        # 2. Embed the Element Screenshot if provided
        if image_path:
            logger.info(f"Anchoring element screenshot asset from source: {image_path}")
            
            # Write labels and attach image next to the table data
            # Setting anchor point dynamically (2 columns away from data matrix edge)
            anchor_column_index = len(headers) + 2
            anchor_column_letter = chr(64 + anchor_column_index) # Converts int to character like 'E'
            
            ws[f"{anchor_column_letter}1"] = "Visual Audit Capture Log:"
            
            # Wrap image file path inside openpyxl image wrapper
            img = OpenpyxlImage(image_path)
            
            # Scale down image dimension slightly so it scales inside standard layouts
            img.width = 450
            img.height = 300
            
            # Anchor to row 3 to give spacing away from header string
            img.anchor = f"{anchor_column_letter}3"
            ws.add_image(img)
            logger.info(f"Image injected successfully and anchored at cell {img.anchor}.")
            
        # 3. Finalize and Save
        wb.save(filepath)
        logger.info(f"Workbook successfully compiled and written to: {filepath}")
        return filepath
        
    except Exception as e:
        logger.error(f"Failed to compile Excel file with integrated asset tracking: {e}")
        raise