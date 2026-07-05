import csv
from flask import Flask, render_template, send_from_directory, request, redirect, flash, session
import os
from io import StringIO
import pandas as pd

# Import scrapers with try-except
def safe_import(module_name, function_name):
    try:
        module = __import__(module_name, fromlist=[function_name])
        return getattr(module, function_name)
    except Exception:
        return lambda: []

fetch_crypto_data = safe_import('scrapers.crypto_scraper', 'fetch_crypto_data')
fetch_countries_data = safe_import('scrapers.country_scraper', 'fetch_countries_data')
fetch_dog_data = safe_import('scrapers.dog_scraper', 'fetch_dog_data')
fetch_gyansetu_data = safe_import('scrapers.gyansetu_api', 'fetch_gyansetu_data')
fetch_nasa_data = safe_import('scrapers.nasa_scraper', 'fetch_nasa_data')

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'

# Global variables to store last fetched data for CSV download
last_crypto_data = []
last_countries_data = []
last_dogs_data = []
last_gyansetu_data = []
last_nasa_data = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")

@app.route("/learn-more")
def learn_more():
    return render_template("learnmore.html")

@app.route("/web-scraping")
def web_scraping():
    return render_template("webscraping.html")

@app.route("/static-scraping")
def static_scraping():
    return render_template("static_scraping.html")

@app.route("/dynamic-scraping")
def dynamic_scraping():
    return render_template("dynamic_scraping.html")

@app.route("/api-scraping")
def api_scraping():
    return render_template("api_scraping.html")

@app.route("/books-dataset")
def books_dataset():
    data = []
    with open("static/datasets/books.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return render_template("books_dataset.html", data=data, title="Book To Scrape Dataset")

@app.route("/quotes-dataset")
def quotes_dataset():
    data = []
    with open("static/datasets/quotes_to_scrape.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return render_template("quotes_dataset.html", data=data, title="Quotes to Scrape Dataset")

@app.route("/fake-jobs")
def fake_jobs():
    data = []
    with open("static/datasets/fake_jobs.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return render_template("fake_jobs.html", data=data, title="Fake Job Dataset")

@app.route("/hockey-dataset")
def hockey_dataset():
    data = []
    with open("static/datasets/hockey_teams.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return render_template("hockey_dataset.html", data=data, title="Hockey Teams Data Dataset")

@app.route("/reddit-dataset")
def reddit_dataset():
    data = []
    with open("static/datasets/old_reddit_posts.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return render_template("reddit_dataset.html", data=data, title="Old Reddit Dataset")

@app.route("/amazon-dataset")
def amazon_dataset():
    data = []
    try:
        with open("static/datasets/amazon_laptops.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
    except:
        pass
    return render_template("amazon_dataset.html", data=data, title="Amazon Laptops Dataset")

@app.route("/goodreads-dataset")
def goodreads_dataset():
    data = []
    try:
        with open("static/datasets/books.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
    except:
        pass
    return render_template("goodreads_dataset.html", data=data, title="Goodreads Dataset")

@app.route("/flipkart-dataset")
def flipkart_dataset():
    return render_template("flipkart_dataset.html")

@app.route("/download/<filename>")
def download_file(filename):
    return send_from_directory(os.path.join(app.root_path, "static/datasets"), filename, as_attachment=True)

# New API Project Routes
@app.route("/api-projects")
def api_projects():
    return render_template("api_projects.html")

@app.route("/api/crypto")
def api_crypto():
    global last_crypto_data
    data = fetch_crypto_data()
    last_crypto_data = data
    return render_template("api_crypto.html", data=data, title="Crypto Tracker")

@app.route("/api/countries")
def api_countries():
    global last_countries_data
    data = fetch_countries_data()
    last_countries_data = data
    return render_template("api_countries.html", data=data, title="Country Explorer")

@app.route("/api/dogs")
def api_dogs():
    global last_dogs_data
    data = fetch_dog_data()
    last_dogs_data = data
    return render_template("api_dogs.html", data=data, title="Dog API Project")

@app.route("/api/gyansetu")
def api_gyansetu():
    global last_gyansetu_data
    data = fetch_gyansetu_data()
    last_gyansetu_data = data
    return render_template("api_gyansetu.html", data=data, title="Gyan Setu")

@app.route("/api/nasa")
def api_nasa():
    global last_nasa_data
    data = fetch_nasa_data()
    last_nasa_data = data
    return render_template("api_nasa.html", data=data, title="NASA Space Explorer")

# CSV Download Routes for API Projects
@app.route("/download/crypto")
def download_crypto():
    if not last_crypto_data:
        return "No data available for download", 400
    
    # Create CSV in memory
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=last_crypto_data[0].keys())
    writer.writeheader()
    writer.writerows(last_crypto_data)
    
    # Prepare response
    output.seek(0)
    from flask import make_response
    response = make_response(output.getvalue())
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = "attachment; filename=crypto_data.csv"
    return response

@app.route("/download/countries")
def download_countries():
    if not last_countries_data:
        return "No data available for download", 400
    
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=last_countries_data[0].keys())
    writer.writeheader()
    writer.writerows(last_countries_data)
    
    output.seek(0)
    from flask import make_response
    response = make_response(output.getvalue())
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = "attachment; filename=countries_data.csv"
    return response

@app.route("/download/dogs")
def download_dogs():
    if not last_dogs_data:
        return "No data available for download", 400
    
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=last_dogs_data[0].keys())
    writer.writeheader()
    writer.writerows(last_dogs_data)
    
    output.seek(0)
    from flask import make_response
    response = make_response(output.getvalue())
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = "attachment; filename=dogs_data.csv"
    return response

@app.route("/download/gyansetu")
def download_gyansetu():
    if not last_gyansetu_data:
        return "No data available for download", 400
    
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=last_gyansetu_data[0].keys())
    writer.writeheader()
    writer.writerows(last_gyansetu_data)
    
    output.seek(0)
    from flask import make_response
    response = make_response(output.getvalue())
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = "attachment; filename=gyansetu_data.csv"
    return response

@app.route("/download/nasa")
def download_nasa():
    if not last_nasa_data:
        return "No data available for download", 400
    
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=last_nasa_data[0].keys())
    writer.writeheader()
    writer.writerows(last_nasa_data)
    
    output.seek(0)
    from flask import make_response
    response = make_response(output.getvalue())
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = "attachment; filename=nasa_data.csv"
    return response

import pandas as pd
from flask import render_template

@app.route("/amazon-selenium-dataset")
def amazon_selenium_dataset():
    csv_path = "static/datasets/amazon_laptops_selenium.csv"
    df = pd.read_csv(csv_path)
    data = df.to_dict(orient="records")
    return render_template("amazon_dataset.html", data=data)

@app.route("/goodreads-selenium-dataset")
def goodreads_selenium_dataset():
    data = []
    with open("static/datasets/goodreads_selenium.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return render_template("goodreads_dataset.html", data=data)


@app.route("/flipkart-selenium-dataset")
def flipkart_selenium_dataset():
    data = []
    with open("static/datasets/flipkart_selenium.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return render_template("flipkart_dataset.html", data=data)

@app.route("/imdb-selenium-dataset")
def imdb_selenium_dataset():
    data = []
    with open("static/datasets/imdb_top250.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return render_template("imdb_dataset.html", data=data)

@app.route("/remoteok-selenium-dataset")
def remoteok_selenium_dataset():
    data = []
    with open("static/datasets/remoteok_jobs.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return render_template("remoteok_dataset.html", data=data)

# Contact Form Route
@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    # Save the message to a file for now (you can set up email sending later)
    with open("contact_messages.txt", "a", encoding="utf-8") as f:
        f.write(f"Name: {name}\n")
        f.write(f"Email: {email}\n")
        f.write(f"Message: {message}\n")
        f.write("-" * 50 + "\n")

    flash("Thank you for your message! I will get back to you soon.", "success")
    return redirect("/portfolio#contact")

if __name__ == "__main__":
    app.run(debug=True)