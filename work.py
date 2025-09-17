from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import pandas as pd
import time
import schedule


def job_scraper():
    service = Service(executable_path="chromedriver.exe") 
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    wait = WebDriverWait(driver, 20)

    jobs = []
    page = 1

    def extract_responsibilities_requirements(detail_url):
        try:
            driver.get(detail_url)
            time.sleep(2)
            soup = BeautifulSoup(driver.page_source, "html.parser")
            detail_div = soup.find("div", class_="job-details")

            responsibilities = ""
            requirements = ""

            if detail_div:
                for section in detail_div.find_all("strong"):
                    heading = section.get_text(strip=True).lower()

                    if "responsibilit" in heading:
                        ul = section.find_next("ul")
                        if ul:
                            responsibilities = "\n".join([li.get_text(strip=True) for li in ul.find_all("li")])

                    if "requirement" in heading or "qualification" in heading:
                        ul = section.find_next("ul")
                        if ul:
                            requirements = "\n".join([li.get_text(strip=True) for li in ul.find_all("li")])

            return responsibilities, requirements

        except Exception as e:
            print(" Error on job detail page:", e)
            return "", ""

    # Main loop
    while len(jobs) < 200:
        url = f"https://www.myjobmag.com/jobs-location/lagos" if page == 1 else f"https://www.myjobmag.com/jobs-location/lagos/{page}"
        print(f"\n Scraping page {page}...")

        driver.get(url)
        time.sleep(3)

        try:
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "ul.job-list")))
            soup = BeautifulSoup(driver.page_source, "html.parser")
            job_list = soup.select("li.job-list-li")

            if not job_list:
                print("No job listings found.")
                break

            for job in job_list:
                try:
                    title_tag = job.find("h2")
                    title = title_tag.find("a").get_text(strip=True) if title_tag else "Title not found"

                    link_tag = title_tag.find("a") if title_tag else None
                    detail_url = "https://www.myjobmag.com" + link_tag["href"] if link_tag else ""

                    location_tag = job.select_one("span.icon-map-marker + span")
                    location = location_tag.get_text(strip=True) if location_tag else "Location not found"

                    responsibilities, requirements = extract_responsibilities_requirements(detail_url)

                    jobs.append({
                        "Title": title,
                        "Location": location,
                        "Responsibilities": responsibilities,
                        "Requirements": requirements
                    })

                    print(f" [{len(jobs)}] {title} | {location} | Resp: {len(responsibilities.split())} words | Reqs: {len(requirements.split())} words")

                    if len(jobs) >= 200:
                        break

                except Exception as e:
                    print(" Error parsing job:", e)
                    continue

        except Exception as e:
            print(" Error loading page:", e)
            break

        page += 1
        time.sleep(2)

    driver.quit()

    # Save to CSV
    # df = pd.DataFrame(jobs)
    # df.to_csv("myjobmag_lagos_cleaned+.csv", index=False, encoding="utf-8")
    # print("\n Done! Saved to 'myjobmag_lagos_cleaned.csv'")


schedule.every(30).minutes.do(job_scraper)
job_scraper()
while True:
    schedule.run_pending()
    time.sleep(1)
