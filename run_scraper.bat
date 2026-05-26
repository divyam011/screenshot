@echo off
echo Activating Virtual Environment...
call .venv\Scripts\activate

echo Running Automation Scraper...
python scraper.py

pause