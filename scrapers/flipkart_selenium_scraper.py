from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import csv, os, time

def first_text(product, selectors):
    for selector in selectors:
        try:
            text = product.find_element(By.CSS_SELECTOR, selector).text.strip()
            if text:
                return text
        except:
            pass
    return "N/A"

def scrape_flipkart_shoes():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.get("https://www.flipkart.com/search?q=shoes")
    time.sleep(6)

    products = driver.find_elements(By.CSS_SELECTOR, "div[data-id]")
    print("Products found:", len(products))

    data = []

    for product in products:
        brand = first_text(product, [
            "div.syl9yP",
            "div._2WkVRV"
        ])

        title = first_text(product, [
            "a.WKTcLC",
            "a.IRpwTa",
            "a.wjcEIp",
            "a[title]"
        ])

        price = first_text(product, [
            "div.Nx9bqj",
            "div._30jeq3",
            "div._25b18c"
        ])

        discount = first_text(product, [
            "div.UkUFwK",
            "div._3Ay6Sb",
            "span"
        ])

        if brand != "N/A" or title != "N/A" or price != "N/A":
            data.append({
                "Brand": brand,
                "Title": title,
                "Price": price,
                "Discount": discount
            })

    driver.quit()

    csv_path = os.path.join("static", "datasets", "flipkart_selenium.csv")

    with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["Brand", "Title", "Price", "Discount"])
        writer.writeheader()
        writer.writerows(data)

    print("Rows saved:", len(data))

if __name__ == "__main__":
    scrape_flipkart_shoes()