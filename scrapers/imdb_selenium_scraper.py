from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import csv
import os
import time

def scrape_imdb_top250():
    options = Options()
    options.add_argument("--start-maximized")
    # Optional: headless mode
    # options.add_argument("--headless=new")
    
    driver = webdriver.Chrome(options=options)
    driver.get("https://www.imdb.com/chart/top/")
    time.sleep(5)
    
    movies = driver.find_elements(By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")
    print("Movies found:", len(movies))
    
    data = []
    
    for movie in movies[:50]:  # First 50 movies for quick test
        try:
            rank = movie.find_element(By.CSS_SELECTOR, "h3").text.split(".")[0]
            title = movie.find_element(By.CSS_SELECTOR, "h3").text.split(".", 1)[1].strip()
            year = movie.find_element(By.CSS_SELECTOR, ".sc-479faa3c-8").text
            rating = movie.find_element(By.CSS_SELECTOR, ".ipc-rating-star--rating").text
            
            data.append({
                "Rank": rank,
                "Title": title,
                "Year": year,
                "Rating": rating
            })
        except Exception as e:
            print(f"Error parsing movie: {e}")
            continue
    
    driver.quit()
    
    csv_path = os.path.join("static", "datasets", "imdb_top250.csv")
    
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["Rank", "Title", "Year", "Rating"])
        writer.writeheader()
        writer.writerows(data)
    
    print("IMDb data saved! Rows saved:", len(data))

if __name__ == "__main__":
    scrape_imdb_top250()
