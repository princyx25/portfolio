from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import csv
import os
import time

def scrape_remoteok():
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless=new")
    
    driver = webdriver.Chrome(options=options)
    driver.get("https://remoteok.com/")
    time.sleep(5)
    
    jobs = driver.find_elements(By.CSS_SELECTOR, ".job")
    print("Jobs found:", len(jobs))
    
    data = []
    
    for job in jobs[:30]:
        try:
            title = job.find_element(By.CSS_SELECTOR, "h2").text
            company = job.find_element(By.CSS_SELECTOR, "h3").text
            location = job.find_element(By.CSS_SELECTOR, ".location").text
            tags = [tag.text for tag in job.find_elements(By.CSS_SELECTOR, ".tag")]
            
            data.append({
                "Title": title,
                "Company": company,
                "Location": location,
                "Tags": ", ".join(tags)
            })
        except Exception as e:
            print(f"Error parsing job: {e}")
            continue
    
    driver.quit()
    
    csv_path = os.path.join("static", "datasets", "remoteok_jobs.csv")
    
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["Title", "Company", "Location", "Tags"])
        writer.writeheader()
        writer.writerows(data)
    
    print("RemoteOK data saved! Rows saved:", len(data))

if __name__ == "__main__":
    scrape_remoteok()
