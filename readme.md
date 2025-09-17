📄 Glassdoor Data Analyst Job Scraper
This project is a Python web scraper that uses Selenium to extract job listings for data analyst roles in Nigeria from Glassdoor. The scraped data includes job title, company name, location, and job description, and is saved to a CSV file for further analysis.

🚀 Features
✅ Automates browser interaction to load job listings from Glassdoor
✅ Extracts:

Job title

Company name

Job location

Job description

✅ Saves data into a clean, structured CSV file
✅ Includes basic error handling for robustness

🛠 Requirements
You need the following installed:

Google Chrome browser

ChromeDriver (compatible with your Chrome version)

Python packages:

selenium

pandas

📦 Installation
1️⃣ Clone or download this script
2️⃣ Install dependencies:

bash
Copy
Edit
pip install selenium pandas
3️⃣ Download ChromeDriver

Get the appropriate ChromeDriver for your Chrome browser version: https://chromedriver.chromium.org/downloads

Place chromedriver.exe in your project folder (or specify the correct path in the code).

⚡ How to Run
bash
Copy
Edit
python project.py
This will:

Open Chrome

Navigate to the Glassdoor data analyst job listings in Nigeria

Extract job details

Save them into glassdoor_jobs+2.csv

📂 Output
The output is a CSV file:

Copy
Edit
glassdoor_jobs+2.csv
With columns:

title	company	location	description
Data Analyst	Example Corp	Lagos	Job description text...

📝 Notes / Limitations
⚠ Glassdoor anti-bot measures:

Glassdoor may block or limit scraping due to bot detection (e.g., Captchas).

Use delays (time.sleep) or smarter waits (WebDriverWait) to avoid being flagged.