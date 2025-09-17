from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import pandas as pd
import time

# Setup
service = Service(executable_path="chromedriver.exe")
driver = webdriver.Chrome(service=service)
driver.maximize_window()
wait = WebDriverWait(driver, 20)

jobs = []
page = 1

while len(jobs) < 200:
    url = f"https://www.myjobmag.com/jobs-location/lagos" if page == 1 else f"https://www.myjobmag.com/jobs-location/lagos/{page}"
    print(f"\n Scraping page {page}...")

    driver.get(url)
    time.sleep(3)  # Let the page load a bit

    try:
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "ul.job-list")))
        html = driver.page_source
        soup = BeautifulSoup(html, "html.parser")

        job_list = [
    job for job in soup.select("li.job-list-li")
    if job.find("h2") and job.find("li", {"id": "job-date"}) and job.find("li", class_="job-desc")
]


        if not job_list:
            print("No job listings found.")
            break

        for job in job_list:
            try:
                title_tag = job.find("h2")
                title = title_tag.find("a").get_text(strip=True) if title_tag and title_tag.find("a") else "Title not found"

                date_tag = job.find("li", id="job-date")
                job_date = date_tag.get_text(strip=True) if date_tag else "Date not found"

            
                jobs.append({
                    "Title": title,
                    "Job Date": job_date,
                })

                print(f" [{len(jobs)}] {title} | {job_date}")

                if len(jobs) >= 600:
                    break

            except Exception as e:
                print(f" Error extracting a job: {e}")
                continue

    except Exception as e:
        print(f" Page load error: {e}")
        break

    page += 1
    time.sleep(2)

driver.quit()

# Save to CSV
df = pd.DataFrame(jobs)
df.to_csv("myjobmag_lagos.csv", index=False, encoding="utf-8")
print("\n Done! Saved to 'visuals.csv'")
