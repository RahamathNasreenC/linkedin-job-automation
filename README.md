# LinkedIn Job Automation Bot

## Overview
This project automates LinkedIn job searching using Python and Selenium.

The bot:
- Opens LinkedIn login page
- Searches for Java Developer Contract jobs
- Automatically scrolls through job listings
- Extracts job-related information
- Saves extracted data into a CSV file

## Technologies Used
- Python
- Selenium
- WebDriver Manager

## Features
- Browser automation
- Dynamic scrolling
- Job data extraction
- CSV export

## Project Files
- main.py → Main automation script
- jobs.csv → Extracted job data
- requirements.txt → Required Python packages

## How to Run

### Install dependencies
pip install -r requirements.txt

### Run the project
python main.py

## Workflow
1. Opens LinkedIn login page
2. User logs in manually
3. Opens job search page
4. Scrolls through job listings
5. Extracts job information
6. Saves extracted data into CSV

## Note
Manual LinkedIn login is used due to LinkedIn security restrictions against automated authentication.