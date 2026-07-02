from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import csv, os, time

def scrape_goodreads_books():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.get("https://www.goodreads.com/list/show/1.Best_Books_Ever")
    time.sleep(5)

    books = driver.find_elements(By.CSS_SELECTOR, "tr[itemtype='http://schema.org/Book']")
    data = []

    for book in books[:50]:
        try:
            title = book.find_element(By.CSS_SELECTOR, "a.bookTitle span").text
        except:
            title = "N/A"

        try:
            author = book.find_element(By.CSS_SELECTOR, "a.authorName span").text
        except:
            author = "N/A"

        try:
            rating = book.find_element(By.CSS_SELECTOR, "span.minirating").text
        except:
            rating = "N/A"

        data.append({
            "Title": title,
            "Author": author,
            "Rating": rating
        })

    driver.quit()

    csv_path = os.path.join("static", "datasets", "goodreads_selenium.csv")

    with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["Title", "Author", "Rating"])
        writer.writeheader()
        writer.writerows(data)

    return data

if __name__ == "__main__":
    scrape_goodreads_books()
    print("Goodreads Selenium CSV created successfully!")