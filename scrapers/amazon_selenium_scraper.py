from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time
import os

def scrape_amazon_laptops():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=options)

    url = "https://www.amazon.in/s?k=laptop"
    driver.get(url)
    time.sleep(5)

    if "captcha" in driver.page_source.lower():
        print("Captcha detected. Stop scraping.")
        driver.quit()
        return []

    products = driver.find_elements(By.CSS_SELECTOR, "div.s-result-item[data-component-type='s-search-result']")

    data = []

    for item in products:
        try:
            title = item.find_element(By.CSS_SELECTOR, "h2 span").text
        except:
            title = "N/A"

        try:
            price = item.find_element(By.CSS_SELECTOR, "span.a-price-whole").text
        except:
            price = "N/A"

        try:
            rating = item.find_element(By.CSS_SELECTOR, "span.a-icon-alt").text
        except:
            rating = "N/A"

        try:
            link = item.find_element(By.CSS_SELECTOR, "a.a-link-normal.s-no-outline").get_attribute("href")
        except:
            link = "N/A"

        if title != "N/A":
            data.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Link": link
            })

    driver.quit()

    csv_path = os.path.join("static", "datasets", "amazon_laptops_selenium.csv")
    df = pd.DataFrame(data)
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")

    return data


if __name__ == "__main__":
    scrape_amazon_laptops()
    print("Amazon Selenium CSV created successfully!")