import csv
import os
from io import StringIO

import pandas as pd
from flask import Flask, abort, flash, redirect, render_template, request, send_from_directory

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
    scan_ml_notebooks,
    scan_powerbi_dashboards,
    scan_web_scraping_projects,
)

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
    return render_template("btech_journey.html")


@app.route("/senior-secondary-journey")
def senior_secondary_journey():
    return render_template("senior_secondary_journey.html")


@app.route("/matriculation-journey")
def matriculation_journey():
    return render_template("matriculation_journey.html")

@app.route("/internship/week/<int:week_number>")
def internship_week_detail(week_number):
    week = INTERNSHIP_WEEKS.get(week_number)

    if week is None:
        abort(404)

    scraping_categories, scraping_projects = scan_web_scraping_projects(app.root_path)
    powerbi_dashboards = scan_powerbi_dashboards(app.root_path)
    ml_notebooks = scan_ml_notebooks(app.root_path)
    faqflow_screenshots = resolve_faqflow_screenshots(app.root_path)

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
    },

    2: {
        "title": "Web Scraping and Data Collection",
        "subtitle": "Collecting and Structuring Web Data",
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
            "Beautiful Soup",
            "Requests",
            "Pandas",
            "GitHub",
            "Data Collection",
        ],
        "achievement": (
            "Created multiple structured datasets by scraping information from "
            "different public websites."
        ),
        "duration": "Week 2 of 6 — Codroid Hub AI/ML Internship",
        "github_url": "UPDATE_WEEK_2_GITHUB_URL",
        "linkedin_url": "UPDATE_WEEK_2_LINKEDIN_URL",
        "intro": (
            "Web scraping is the process of collecting structured information "
            "from websites and APIs. During this week I learned how to inspect "
            "HTML, automate browsers, call public APIs, clean data with Pandas "
            "and export results into reusable CSV files."
        ),
    },

    3: {
        "title": "Flask, Portfolio and Power BI",
        "subtitle": "Web Development and Data Visualisation",
        "icon": "fa-solid fa-laptop-code",
        "description": (
            "The third week focused on building web applications with Flask "
            "and presenting data through interactive Power BI dashboards."
        ),
        "topics": [
            "Flask Fundamentals",
            "Routes and Templates",
            "Jinja Templating",
            "HTML and CSS Integration",
            "Power BI",
            "Data Cleaning",
        ],
        "activities": [
            "Created Flask routes and rendered HTML templates.",
            "Connected CSS and static files with Flask.",
            "Built and deployed my personal portfolio website.",
            "Cleaned datasets before visualisation.",
            "Created charts, measures and dashboards in Power BI.",
        ],
        "skills": [
            "Flask",
            "Jinja",
            "HTML",
            "CSS",
            "Power BI",
            "Data Cleaning",
        ],
        "achievement": (
            "Built a responsive Flask portfolio and created a professional "
            "Power BI dashboard from a cleaned dataset."
        ),
        "duration": "Week 3 of 6 — Codroid Hub AI/ML Internship",
        "github_url": "UPDATE_WEEK_3_GITHUB_URL",
        "linkedin_url": "UPDATE_WEEK_3_LINKEDIN_URL",
        "portfolio_project": {
            "title": "Personal Flask Portfolio",
            "purpose": (
                "A responsive portfolio website showcasing my education, "
                "internship journey, web scraping projects, machine learning "
                "work and AI integrations."
            ),
            "technologies": ["Python", "Flask", "Jinja", "HTML", "CSS", "JavaScript"],
            "sections": [
                "About Me",
                "Skills",
                "Projects",
                "Journey",
                "Contact",
            ],
            "live_url": "",
            "github_url": PROFILE_GITHUB,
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

if __name__ == "__main__":
    app.run(debug=True)