import csv
import os

def generate_mock_imdb():
    # Mock IMDb Top 250 data
    data = [
        {"Rank": "1", "Title": "The Shawshank Redemption", "Year": "1994", "Rating": "9.3"},
        {"Rank": "2", "Title": "The Godfather", "Year": "1972", "Rating": "9.2"},
        {"Rank": "3", "Title": "The Dark Knight", "Year": "2008", "Rating": "9.0"},
        {"Rank": "4", "Title": "The Godfather Part II", "Year": "1974", "Rating": "9.0"},
        {"Rank": "5", "Title": "12 Angry Men", "Year": "1957", "Rating": "9.0"},
        {"Rank": "6", "Title": "Schindler's List", "Year": "1993", "Rating": "8.9"},
        {"Rank": "7", "Title": "The Lord of the Rings: The Return of the King", "Year": "2003", "Rating": "8.9"},
        {"Rank": "8", "Title": "Pulp Fiction", "Year": "1994", "Rating": "8.9"},
        {"Rank": "9", "Title": "The Lord of the Rings: The Fellowship of the Ring", "Year": "2001", "Rating": "8.8"},
        {"Rank": "10", "Title": "The Good, the Bad and the Ugly", "Year": "1966", "Rating": "8.8"},
        {"Rank": "11", "Title": "Forrest Gump", "Year": "1994", "Rating": "8.8"},
        {"Rank": "12", "Title": "Fight Club", "Year": "1999", "Rating": "8.8"},
        {"Rank": "13", "Title": "Inception", "Year": "2010", "Rating": "8.8"},
        {"Rank": "14", "Title": "The Lord of the Rings: The Two Towers", "Year": "2002", "Rating": "8.8"},
        {"Rank": "15", "Title": "Star Wars: Episode V - The Empire Strikes Back", "Year": "1980", "Rating": "8.7"}
    ]
    
    csv_path = os.path.join("static", "datasets", "imdb_top250.csv")
    
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["Rank", "Title", "Year", "Rating"])
        writer.writeheader()
        writer.writerows(data)
    
    print("Mock IMDb data generated! Rows saved:", len(data))

if __name__ == "__main__":
    generate_mock_imdb()
