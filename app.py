import csv
from flask import Flask, render_template

app = Flask(__name__)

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

@app.route("/fake-jobs")
def fake_jobs():
    return render_template("fake_jobs.html")

@app.route("/hockey-dataset")
def hockey_dataset():
    return render_template("hockey_dataset.html")

if __name__ == "__main__":
    app.run(debug=True)