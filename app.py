import csv
import os
from io import StringIO
from pathlib import Path

import pandas as pd
from flask import Flask, abort, flash, redirect, render_template, request, send_from_directory, send_file, jsonify


from internship_data import (
    AI_PROJECT_CYCLE,
    DATA_CLEANING_STEPS,
    FAQFLOW_SCREENSHOTS,
    FLASK_LEARNING,
    GEMINI_COMMON_ERRORS,
    GEMINI_SECURITY_POINTS,
    GEMINI_SETUP_STEPS,
    GOOGLE_AI_STUDIO_URL,
    PROBLEM_SCOPING,
    PROFILE_GITHUB,
    PROFILE_LINKEDIN,
    resolve_faqflow_screenshots,
    scan_blogs,
    scan_ml_notebooks,
    scan_powerbi_dashboards,
    scan_web_scraping_projects,
)
def get_memory_images(folder_name):
    folder_path = os.path.join(
        app.static_folder,
        "images",
        folder_name
    )

    allowed_extensions = {
        ".jpg",
        ".jpeg",
        ".png",
        ".webp"
    }

    memories = []

    if not os.path.isdir(folder_path):
        return memories

    for filename in sorted(os.listdir(folder_path)):
        extension = os.path.splitext(filename)[1].lower()

        if extension not in allowed_extensions:
            continue

        caption = os.path.splitext(filename)[0]
        caption = caption.replace("_", " ").replace("-", " ").title()

        memories.append({
            "filename": filename,
            "caption": caption
        })

    return memories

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

WEEK_TEXT_FIELDS = (
    "title",
    "subtitle",
    "description",
    "icon",
    "achievement",
    "github_url",
    "linkedin_url",
)
WEEK_LIST_FIELDS = (
    "topics",
    "activities",
    "skills",
    "resources",
    "projects",
    "images",
    "documents",
    "sections",
)


def normalize_week_entry(week_data):
    defaults = {
        "title": "",
        "subtitle": "",
        "description": "",
        "icon": "fa-solid fa-calendar-week",
        "achievement": "",
        "github_url": "",
        "linkedin_url": "",
    }
    defaults.update(week_data)

    for field in WEEK_TEXT_FIELDS:
        value = defaults.get(field)
        defaults[field] = value if isinstance(value, str) else ""

    for field in WEEK_LIST_FIELDS:
        value = defaults.get(field)
        if value is None:
            defaults[field] = []
        elif isinstance(value, list):
            defaults[field] = value
        else:
            defaults[field] = [value]

    return defaults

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

@app.route("/internship-journey")
def internship_journey():
    return render_template("internship_journey.html")


@app.route("/btech-journey")
def btech_journey():
    memories = get_memory_images("btech")

    return render_template(
        "btech_journey.html",
        memories=memories,
        memory_folder="images/btech"
    )

@app.route("/senior-secondary-journey")
def senior_secondary_journey():
    memories = get_memory_images("class12")

    return render_template(
        "senior_secondary_journey.html",
        memories=memories,
        memory_folder="images/class12"
    )

@app.route("/matriculation-journey")
def matriculation_journey():
    memories = get_memory_images("class10")

    return render_template(
        "matriculation_journey.html",
        memories=memories,
        memory_folder="images/class10"
    )

@app.route("/internship/week/<int:week_number>")
def internship_week_detail(week_number):
    week = INTERNSHIP_WEEKS.get(week_number)

    if week is None:
        abort(404)

    scraping_categories, scraping_projects = scan_web_scraping_projects(app.root_path)
    powerbi_dashboards = scan_powerbi_dashboards(app.root_path)
    ml_notebooks = scan_ml_notebooks(app.root_path)
    faqflow_screenshots = resolve_faqflow_screenshots(app.root_path)
    blogs = scan_blogs(app.root_path)

    # SEO meta tags data
    meta_title = f"Internship Week {week_number} — {week['title']} | Princy Jaat Portfolio"
    meta_description = week['description']

    return render_template(
        "internship_week_detail.html",
        week=week,
        week_number=week_number,
        profile_github=PROFILE_GITHUB,
        profile_linkedin=PROFILE_LINKEDIN,
        ai_project_cycle=AI_PROJECT_CYCLE,
        problem_scoping=PROBLEM_SCOPING,
        scraping_categories=scraping_categories,
        scraping_projects=scraping_projects,
        flask_learning=FLASK_LEARNING,
        data_cleaning_steps=DATA_CLEANING_STEPS,
        powerbi_dashboards=powerbi_dashboards,
        ml_notebooks=ml_notebooks,
        gemini_setup_steps=GEMINI_SETUP_STEPS,
        gemini_security_points=GEMINI_SECURITY_POINTS,
        gemini_common_errors=GEMINI_COMMON_ERRORS,
        google_ai_studio_url=GOOGLE_AI_STUDIO_URL,
        faqflow_screenshots=faqflow_screenshots,
        blogs=blogs,
        meta_title=meta_title,
        meta_description=meta_description,
    )


INTERNSHIP_WEEKS = {
    1: {
        "title": "Introduction to Artificial Intelligence",
        "subtitle": "AI Fundamentals and Problem Scoping",
        "icon": "fa-solid fa-lightbulb",
        "description": (
            "During the first week, I learned the fundamentals of Artificial "
            "Intelligence and understood how real-world business problems are "
            "converted into clearly defined AI problems."
        ),
        "topics": [
            "Introduction to Artificial Intelligence",
            "Applications of AI",
            "AI Problem Scoping",
            "AI Project Cycle",
            "Problem Statement Development",
            "Overview of Python Libraries",
        ],
        "activities": [
            "Studied the stages of the AI project cycle.",
            "Practised defining goals, stakeholders and project constraints.",
            "Wrote a technical blog introducing Grok AI & ChatGPT.",
            "Explored commonly used Python libraries for AI and data analysis.",
        ],
        "skills": [
            "AI Fundamentals",
            "Problem Scoping",
            "Technical Writing",
            "Project Planning",
        ],
        "achievement": (
            "Developed a clear understanding of how an AI project moves from "
            "problem identification to implementation."
        ),
        "duration": "Week 1 of 6 — Codroid Hub AI/ML Internship",
        "github_url": "UPDATE_WEEK_1_GITHUB_URL",
        "linkedin_url": "UPDATE_WEEK_1_LINKEDIN_URL",
        "resources": [
            {
                "title": "Backend Workflow of Grok AI",
                "type": "pdf",
                "path": "documents/blogs/Grok AI Blog.pdf",
                "description": (
                    "A technical blog explaining Grok AI architecture, backend "
                    "workflow and how modern generative models process requests."
                ),
                "icon": "fa-solid fa-robot",
            },
            {
                "title": "Backend Workflow of ChatGPT",
                "type": "pdf",
                "path": "documents/blogs/Chatgpt Blog.pdf",
                "description": (
                    "A detailed blog covering ChatGPT backend workflow, model "
                    "behaviour and practical AI application design."
                ),
                "icon": "fa-brands fa-openai",
            },
        ],
        "ai_intro": {
            "what_is_ai": "Artificial Intelligence is the simulation of human intelligence in machines that are programmed to think, learn, and solve problems.",
            "why_ai": "AI automates repetitive tasks, provides data-driven insights, enables personalized experiences, and solves complex problems at scale.",
            "applications": [
                "Virtual Assistants (Siri, Alexa)",
                "Recommendation Systems (Netflix, Spotify)",
                "Image Recognition (Medical Imaging, Self-Driving Cars)",
                "Natural Language Processing (Chatbots, Translation)",
                "Predictive Analytics (Stock Market, Healthcare)",
            ],
            "ai_ml_dl": {
                "ai": "The broad concept of machines mimicking human intelligence.",
                "ml": "A subset of AI that uses algorithms to learn from data.",
                "dl": "A subset of ML that uses neural networks with multiple layers.",
            },
        },
        "project_cycle": [
            {
                "number": 1,
                "title": "Problem Scoping",
                "icon": "fa-solid fa-bullseye",
                "meaning": "Define the business problem and translate it into a measurable AI goal.",
                "importance": "Clear scoping prevents building the wrong solution and wasted effort.",
                "process": "Identify stakeholders, constraints, success metrics and required data.",
                "example": "A retailer wants to predict which customers may churn within 30 days.",
                "output": "Problem statement, goals, constraints and data requirements document.",
            },
            {
                "number": 2,
                "title": "Data Acquisition",
                "icon": "fa-solid fa-database",
                "meaning": "Collect the raw data needed to train or evaluate an AI solution.",
                "importance": "Models cannot learn without relevant, accessible and legally usable data.",
                "process": "Gather data from databases, APIs, files, sensors or web sources.",
                "example": "Download customer transaction logs and support ticket history as CSV files.",
                "output": "Raw datasets stored in a usable format such as CSV, JSON or a database.",
            },
            {
                "number": 3,
                "title": "Data Exploration",
                "icon": "fa-solid fa-magnifying-glass-chart",
                "meaning": "Understand patterns, quality issues and relationships inside the data.",
                "importance": "Exploration reveals missing values, outliers and features worth modelling.",
                "process": "Use summary statistics, visualisations and domain checks.",
                "example": "Plot monthly churn rate and inspect missing values in customer age.",
                "output": "Exploratory analysis report and cleaned dataset plan.",
            },
            {
                "number": 4,
                "title": "Modelling",
                "icon": "fa-solid fa-gears",
                "meaning": "Train an algorithm that learns patterns from the prepared data.",
                "importance": "The model converts historical patterns into predictions or decisions.",
                "process": "Select features, split data, train models and tune parameters.",
                "example": "Train a random forest classifier on past churn labels.",
                "output": "Trained model ready for evaluation.",
            },
            {
                "number": 5,
                "title": "Evaluation",
                "icon": "fa-solid fa-chart-line",
                "meaning": "Measure how well the model performs on unseen data.",
                "importance": "Evaluation confirms whether the solution meets the business goal.",
                "process": "Use metrics such as accuracy, precision, recall, RMSE or F1-score.",
                "example": "Compare precision and recall for churn prediction on a test set.",
                "output": "Evaluation report with chosen metrics and model comparison.",
            },
            {
                "number": 6,
                "title": "Deployment or Implementation",
                "icon": "fa-solid fa-rocket",
                "meaning": "Integrate the model into a real application or workflow.",
                "importance": "Value is created only when users can access the AI solution reliably.",
                "process": "Build APIs, dashboards or embedded features and monitor usage.",
                "example": "Deploy a Flask endpoint that returns churn risk for a customer ID.",
                "output": "Live AI feature, dashboard or automated workflow.",
            },
            {
                "number": 7,
                "title": "Feedback and Improvement",
                "icon": "fa-solid fa-arrows-rotate",
                "meaning": "Collect user feedback and retrain or refine the solution over time.",
                "importance": "Real-world data changes, so models must be monitored and improved.",
                "process": "Track errors, gather feedback, refresh data and re-evaluate performance.",
                "example": "Retrain the churn model quarterly with new customer activity data.",
                "output": "Updated model version and improvement roadmap.",
            },
        ],
        "problem_scoping_example": {
            "title": "Student Dropout Prediction System (Example)",
            "stakeholders": ["School Administration", "Teachers", "Students", "Parents"],
            "problem": "Identifying students at risk of dropping out early to provide timely support.",
            "location": "Academic institution with student performance and attendance data.",
            "reason": "Reducing dropout rates improves student outcomes and institutional performance.",
            "goal": "Predict dropout risk with at least 80% accuracy one semester in advance.",
            "constraints": ["Limited historical data", "Privacy regulations on student data", "Budget constraints"],
            "required_data": ["Attendance records", "Grades", "Demographic information", "Engagement metrics"],
        },
    },

    2: {
        "title": "Web Scraping and Data Collection",
        "subtitle": "Static, Dynamic and API Scraping",
        "icon": "fa-solid fa-spider",
        "description": (
            "In the second week, I learned how to collect publicly available "
            "data from static and dynamic websites and store it in structured "
            "formats for further analysis."
        ),
        "topics": [
            "Web Scraping Fundamentals",
            "Requests Library",
            "Beautiful Soup",
            "Pandas DataFrames",
            "CSV File Creation",
            "Git and GitHub",
        ],
        "activities": [
            "Inspected website HTML using browser developer tools.",
            "Extracted text, links, prices and other web information.",
            "Cleaned scraped data using Pandas.",
            "Exported collected data into CSV files.",
            "Created GitHub repositories and pushed project files.",
        ],
        "skills": [
            "Python",
            "Requests",
            "Beautiful Soup",
            "Selenium",
            "Pandas",
            "JSON",
            "HTML Parsing",
            "CSV",
            "Git",
            "GitHub",
        ],
        "achievement": (
            "Created multiple structured datasets by scraping information from "
            "different public websites."
        ),
        "duration": "Week 2 of 6 — Codroid Hub AI/ML Internship",
        "github_url": "UPDATE_WEEK_2_GITHUB_URL",
        "linkedin_url": "UPDATE_WEEK_2_LINKEDIN_URL",
        "scraping_intro": {
            "what_is_scraping": "Web scraping is the automated process of extracting data from websites.",
            "why_scraping": "It allows collecting large amounts of structured data from the web for analysis, research, or applications.",
            "scraping_vs_api": "APIs are official, structured, and rate-limited; scraping is unofficial, flexible, but must respect robots.txt and terms of service.",
            "why_cleaning": "Scraped data often has missing values, duplicates, or inconsistent formats that need to be fixed before use.",
            "responsible_use": [
                "Follow website robots.txt and terms of service",
                "Avoid collecting private or personal data",
                "Respect rate limits to not overload servers",
                "Use official APIs when available",
                "Identify your scraper with a user-agent",
            ],
        },
        "scraping_categories": [
            {
                "id": "static",
                "title": "Static Web Scraping",
                "icon": "fa-solid fa-code",
                "description": "Extract data from websites that don't require JavaScript to render content.",
                "tools": ["Requests", "Beautiful Soup", "lxml"],
                "topics": ["HTML parsing", "CSS selectors", "XPath", "Pandas for data storage"],
            },
            {
                "id": "dynamic",
                "title": "Dynamic Web Scraping",
                "icon": "fa-solid fa-window-maximize",
                "description": "Extract data from websites that use JavaScript to load content dynamically.",
                "tools": ["Selenium", "Playwright", "Chrome DevTools Protocol"],
                "topics": ["Browser automation", "Waiting for elements", "Scrolling", "Clicking buttons"],
            },
            {
                "id": "api",
                "title": "API Scraping",
                "icon": "fa-solid fa-cloud-arrow-down",
                "description": "Collect structured data from public APIs (the recommended way when available).",
                "tools": ["Requests", "JSON", "Pandas"],
                "topics": ["API endpoints", "Authentication", "Rate limiting", "Pagination"],
            },
        ],
        "workflow": [
            {
                "step": 1,
                "title": "Select Website or API",
                "icon": "fa-solid fa-search",
                "description": "Choose a target source and check if an API is available first.",
            },
            {
                "step": 2,
                "title": "Inspect Page or Endpoint",
                "icon": "fa-solid fa-code-compare",
                "description": "Use browser dev tools or API docs to understand the structure.",
            },
            {
                "step": 3,
                "title": "Send Request or Automate Browser",
                "icon": "fa-solid fa-paper-plane",
                "description": "Fetch the HTML or API response containing your data.",
            },
            {
                "step": 4,
                "title": "Extract Required Data",
                "icon": "fa-solid fa-filter",
                "description": "Parse and extract the specific information you need.",
            },
            {
                "step": 5,
                "title": "Clean the Data",
                "icon": "fa-solid fa-broom",
                "description": "Handle missing values, duplicates, and inconsistent formats.",
            },
            {
                "step": 6,
                "title": "Store in DataFrame",
                "icon": "fa-solid fa-table",
                "description": "Organize the cleaned data into a structured format.",
            },
            {
                "step": 7,
                "title": "Export to CSV",
                "icon": "fa-solid fa-file-csv",
                "description": "Save the final dataset for future use.",
            },
            {
                "step": 8,
                "title": "Upload to GitHub",
                "icon": "fa-brands fa-github",
                "description": "Version control and share your work.",
            },
        ],
    },

    3: {
    "title": "Flask, Portfolio and Power BI",
    "subtitle": "Web Development, Data Cleaning and Dashboard Design",
    "icon": "fa-solid fa-chart-column",

    "description": (
        "During the third week, I learned Flask fundamentals, created my "
        "portfolio website, cleaned datasets using Pandas and designed "
        "interactive Power BI dashboards."
    ),

    "topics": [
        "Flask Application Setup",
        "Flask Routes",
        "Jinja Templates",
        "Static Files",
        "HTML and CSS Integration",
        "Portfolio Development",
        "Data Cleaning",
        "Power BI Dashboards",
    ],

    "activities": [
        "Created and ran a Flask web application.",
        "Built routes and connected HTML templates.",
        "Managed CSS, JavaScript and images through the static folder.",
        "Developed a responsive Flask portfolio.",
        "Cleaned datasets using Pandas.",
        "Created professional dashboards in Power BI.",
    ],

    "skills": [
        "Flask",
        "Python",
        "Jinja",
        "HTML",
        "CSS",
        "Pandas",
        "Data Cleaning",
        "Power BI",
    ],

    "achievement": (
        "Built a responsive Flask portfolio and created multiple "
        "Power BI dashboards from cleaned datasets."
    ),

    "duration": "Week 3 of 6 — Codroid Hub AI/ML Internship",

    "github_url": "https://github.com/princyx25",

    "linkedin_url": (
        "https://www.linkedin.com/in/"
        "princy-jaat-3608a5388/"
    ),

    "portfolio_project": {
        "title": "Personal Portfolio Website",
        "description": (
            "A responsive portfolio website developed using Flask, "
            "HTML, CSS and JavaScript to showcase my education, "
            "projects, skills and internship journey."
        ),

        "technologies": [
            "Python",
            "Flask",
            "HTML",
            "CSS",
            "JavaScript",
            "Jinja",
        ],

        "features": [
            "Responsive portfolio layout",
            "Project showcase",
            "Internship journey",
            "Education journey",
            "Contact section",
            "Smooth page transitions",
        ],

        "github_url": "https://github.com/princyx25",

        "live_url": "https://portfolio-i1lq.onrender.com",
    },
},

    4: {
        "title": "Machine Learning Algorithms",
        "subtitle": "Algorithm Library and Model Practice",
        "icon": "fa-solid fa-chart-line",
        "description": (
            "During the fourth week, I studied major machine-learning "
            "algorithms and learned how models are trained, evaluated and "
            "used to make predictions."
        ),
        "topics": [
            "Linear Regression",
            "Multiple Linear Regression",
            "Decision Tree",
            "Random Forest",
            "Logistic Regression",
            "Classification Algorithms",
            "Model Evaluation",
        ],
        "activities": [
            "Prepared datasets for machine-learning models.",
            "Separated features and target variables.",
            "Created training and testing datasets.",
            "Trained regression and classification models.",
            "Compared model performance using evaluation metrics.",
        ],
        "skills": [
            "Scikit-learn",
            "Regression",
            "Classification",
            "Model Training",
            "Model Evaluation",
        ],
        "achievement": (
            "Implemented and compared several regression and classification "
            "algorithms using different datasets."
        ),
        "duration": "Week 4 of 6 — Codroid Hub AI/ML Internship",
        "github_url": "UPDATE_WEEK_4_GITHUB_URL",
        "linkedin_url": "UPDATE_WEEK_4_LINKEDIN_URL",
    },

    5: {
        "title": "Gemini API and AI Integration",
        "subtitle": "Building Generative AI Features",
        "icon": "fa-solid fa-wand-magic-sparkles",
        "description": (
            "The fifth week focused on connecting generative AI models with "
            "Python applications using the Gemini API."
        ),
        "topics": [
            "Gemini API Key Setup",
            "Environment Variables",
            "API Requests",
            "JSON Responses",
            "Prompt Engineering",
            "Knowledge-Based Answers",
        ],
        "activities": [
            "Created and configured a Gemini API key.",
            "Stored sensitive keys safely in environment variables.",
            "Sent prompts from Python to the Gemini model.",
            "Processed generated responses inside Flask applications.",
            "Practised creating clear and structured prompts.",
        ],
        "skills": [
            "Gemini API",
            "Prompt Engineering",
            "API Integration",
            "Environment Variables",
            "JSON",
        ],
        "achievement": (
            "Successfully integrated Gemini into Python and Flask applications "
            "to generate intelligent responses."
        ),
        "duration": "Week 5 of 6 — Codroid Hub AI/ML Internship",
        "github_url": "UPDATE_WEEK_5_GITHUB_URL",
        "linkedin_url": "UPDATE_WEEK_5_LINKEDIN_URL",
        "gemini_project": {
            "title": "CSV + Gemini Q&A Flask App",
            "path": "projects/gemini/",
            "technologies": ["Python", "Flask", "Requests", "Pandas", "Gemini API", "dotenv"],
            "github_url": "UPDATE_WEEK_5_GITHUB_URL",
            "readme_exists": os.path.isfile(
                os.path.join(os.path.dirname(__file__), "projects", "gemini", "README.md")
            ),
        },
    },

    6: {
        "title": "FAQFlow AI — Final Project",
        "subtitle": "AI-Powered Company FAQ and Chatbot Platform",
        "icon": "fa-solid fa-rocket",
        "description": (
            "In the final week, I combined web development, data processing "
            "and generative AI concepts to create a complete AI-powered Flask "
            "application."
        ),
        "topics": [
            "Project Planning",
            "Flask Backend",
            "Responsive Frontend",
            "AI API Integration",
            "Database and Data Handling",
            "Testing and Debugging",
            "Deployment Preparation",
        ],
        "activities": [
            "Defined the project's problem statement and workflow.",
            "Designed the frontend interface.",
            "Developed Flask routes and backend logic.",
            "Integrated the Gemini API.",
            "Tested and corrected application errors.",
            "Prepared the project for demonstration and deployment.",
        ],
        "skills": [
            "Project Development",
            "Flask",
            "Artificial Intelligence",
            "Debugging",
            "Deployment",
        ],
        "achievement": (
            "Completed an end-to-end AI-powered web application using Flask, "
            "Python and generative AI integration."
        ),
        "duration": "Week 6 of 6 — Codroid Hub AI/ML Internship",
        "github_url": "UPDATE_FAQFLOW_GITHUB_URL",
        "linkedin_url": "UPDATE_FAQFLOW_LINKEDIN_URL",
        "faqflow": {
            "name": "FAQFlow AI",
            "tagline": "AI-Powered Company FAQ and Chatbot Platform",
            "status": "In Progress",
            "goal": (
                "Help companies upload business information and answer customer "
                "questions through an embeddable AI chatbot."
            ),
            "summary": (
                "FAQFlow AI combines Flask, structured company data and the "
                "Gemini API to create a knowledge-backed chatbot platform for "
                "businesses."
            ),
            "technologies": [
                "Python",
                "Flask",
                "HTML",
                "CSS",
                "JavaScript",
                "SQLite",
                "Pandas",
                "Gemini API",
                "Beautiful Soup",
                "Requests",
            ],
            "live_url": "UPDATE_FAQFLOW_LIVE_URL",
            "docs_url": "UPDATE_FAQFLOW_DOCS_URL",
            "target_users": [
                "Small businesses",
                "Companies",
                "Support teams",
                "Website administrators",
                "Customers",
                "Internal employees",
            ],
            "features": [
                {"name": "Company Registration", "status": "Planned"},
                {"name": "User Authentication", "status": "Planned"},
                {"name": "Company Dashboard", "status": "Planned"},
                {"name": "CSV, Excel or Text Upload", "status": "Planned"},
                {"name": "FAQ and Data Ingestion", "status": "Planned"},
                {"name": "AI Chatbot", "status": "Planned"},
                {"name": "Database-Backed Company Knowledge", "status": "Planned"},
                {"name": "Gemini API Integration", "status": "Planned"},
                {"name": "Website Embed Widget", "status": "Planned"},
                {"name": "Query Tracking", "status": "Planned"},
                {"name": "Recent Queries Analytics", "status": "Planned"},
                {"name": "FAQ Management", "status": "Planned"},
            ],
            "workflow": [
                "Company registers on the platform",
                "Company uploads business data or FAQs",
                "Data is validated and stored securely",
                "A user asks a natural-language question",
                "Relevant company information is searched",
                "Gemini generates a contextual response",
                "The answer appears inside the chatbot",
                "The query is saved for analytics",
                "The company embeds the widget on its website",
            ],
            "challenges": [
                {
                    "title": "Handling Different Uploaded File Formats",
                    "solution": "Validate file types and normalise CSV, Excel and text uploads into a common structure.",
                },
                {
                    "title": "Matching User Questions with Company Data",
                    "solution": "Search stored company knowledge before sending context to Gemini.",
                },
                {
                    "title": "Gemini API Integration",
                    "solution": "Use environment variables, structured prompts and robust response parsing.",
                },
                {
                    "title": "Database Management",
                    "solution": "Store company profiles, uploaded content and query history in SQLite.",
                },
                {
                    "title": "Preventing Secret-Key Exposure",
                    "solution": "Keep API keys in .env files and never serve them through static folders.",
                },
                {
                    "title": "Creating an Embeddable Widget",
                    "solution": "Provide a lightweight JavaScript snippet companies can add to their websites.",
                },
                {
                    "title": "Error Handling",
                    "solution": "Return friendly messages when uploads fail or the API is unavailable.",
                },
                {
                    "title": "Handling Questions Outside Company Data",
                    "solution": "Instruct the chatbot to respond safely when no relevant company context exists.",
                },
            ],
            "result": (
                "This final project brings together Flask development, data "
                "handling and generative AI to solve a practical business "
                "support problem with an embeddable chatbot experience."
            ),
            "future_improvements": [
                "Better semantic search",
                "Vector database integration",
                "Admin analytics dashboard",
                "Multi-language support",
                "Improved document parsing",
                "Role-based access control",
                "More embed widget customisation",
                "Better website crawling",
            ],
        },
    },
}

# Normalize all week entries
INTERNSHIP_WEEKS = {
    week_number: normalize_week_entry(week_data)
    for week_number, week_data in INTERNSHIP_WEEKS.items()
}
import os
from flask import send_from_directory


@app.route("/certificate/<path:filename>")
def certificate_file(filename):
    certificate_folder = os.path.join(
        app.root_path,
        "static",
        "certificates"
    )

    return send_from_directory(
        certificate_folder,
        filename,
        as_attachment=False
    )

@app.route("/debug-static")
def debug_static():
    cert_folder = os.path.join(app.static_folder, "certificates")

    return jsonify({
        "app_root": app.root_path,
        "static_folder": app.static_folder,
        "cert_folder": cert_folder,
        "folder_exists": os.path.exists(cert_folder),
        "files": os.listdir(cert_folder) if os.path.exists(cert_folder) else []
    })

if __name__ == "__main__":
    app.run(debug=True)