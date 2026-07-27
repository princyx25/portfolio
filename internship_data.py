"""Internship week content, metadata lookups, and filesystem scanners."""

import os
import re
from pathlib import Path

PROFILE_GITHUB = "https://github.com/princyx25"
PROFILE_LINKEDIN = "https://www.linkedin.com/in/princy-jaat-3608a5388/"

GOOGLE_AI_STUDIO_URL = "https://aistudio.google.com/"

CATEGORY_LABELS = {
    "regression": "Regression",
    "classification": "Classification",
    "clustering": "Clustering",
    "association_rules": "Association Rule Mining",
    "time_series": "Time Series",
    "deep_learning": "Deep Learning",
    "recommendation": "Recommendation",
}

SCRAPING_CATEGORY_META = {
    "static_scraping": {
        "title": "Static Web Scraping",
        "type": "Static",
        "icon": "fa-solid fa-file-code",
        "description": (
            "Extract data from HTML pages using requests, Beautiful Soup, "
            "Pandas and CSV export."
        ),
        "technologies": ["Python", "Requests", "Beautiful Soup", "Pandas", "CSV"],
    },
    "dynamic_scraping": {
        "title": "Dynamic Web Scraping",
        "type": "Dynamic",
        "icon": "fa-solid fa-globe",
        "description": (
            "Scrape JavaScript-rendered websites with Selenium, browser "
            "automation and dynamic element handling."
        ),
        "technologies": ["Python", "Selenium", "WebDriver", "Pandas", "CSV"],
    },
    "api_scraping": {
        "title": "API Scraping",
        "type": "API",
        "icon": "fa-solid fa-plug",
        "description": (
            "Collect structured data through REST APIs, parse JSON responses "
            "and convert them into clean Pandas DataFrames."
        ),
        "technologies": ["Python", "Requests", "JSON", "Pandas", "CSV"],
    },
}

SUPPORTED_SCRAPING_EXTENSIONS = {".pdf", ".html", ".ipynb", ".csv", ".xlsx", ".xls"}

AI_PROJECT_CYCLE = [
    {
        "title": "Problem Scoping",
        "icon": "fa-solid fa-bullseye",
        "meaning": "Define the business problem and translate it into a measurable AI goal.",
        "why": "Clear scoping prevents building the wrong solution and wasted effort.",
        "process": "Identify stakeholders, constraints, success metrics and required data.",
        "example": "A retailer wants to predict which customers may churn within 30 days.",
        "output": "Problem statement, goals, constraints and data requirements document.",
    },
    {
        "title": "Data Acquisition",
        "icon": "fa-solid fa-database",
        "meaning": "Collect the raw data needed to train or evaluate an AI solution.",
        "why": "Models cannot learn without relevant, accessible and legally usable data.",
        "process": "Gather data from databases, APIs, files, sensors or web sources.",
        "example": "Download customer transaction logs and support ticket history as CSV files.",
        "output": "Raw datasets stored in a usable format such as CSV, JSON or a database.",
    },
    {
        "title": "Data Exploration",
        "icon": "fa-solid fa-magnifying-glass-chart",
        "meaning": "Understand patterns, quality issues and relationships inside the data.",
        "why": "Exploration reveals missing values, outliers and features worth modelling.",
        "process": "Use summary statistics, visualisations and domain checks.",
        "example": "Plot monthly churn rate and inspect missing values in customer age.",
        "output": "Exploratory analysis report and cleaned dataset plan.",
    },
    {
        "title": "Modelling",
        "icon": "fa-solid fa-gears",
        "meaning": "Train an algorithm that learns patterns from the prepared data.",
        "why": "The model converts historical patterns into predictions or decisions.",
        "process": "Select features, split data, train models and tune parameters.",
        "example": "Train a random forest classifier on past churn labels.",
        "output": "Trained model ready for evaluation.",
    },
    {
        "title": "Evaluation",
        "icon": "fa-solid fa-chart-line",
        "meaning": "Measure how well the model performs on unseen data.",
        "why": "Evaluation confirms whether the solution meets the business goal.",
        "process": "Use metrics such as accuracy, precision, recall, RMSE or F1-score.",
        "example": "Compare precision and recall for churn prediction on a test set.",
        "output": "Evaluation report with chosen metrics and model comparison.",
    },
    {
        "title": "Deployment or Implementation",
        "icon": "fa-solid fa-rocket",
        "meaning": "Integrate the model into a real application or workflow.",
        "why": "Value is created only when users can access the AI solution reliably.",
        "process": "Build APIs, dashboards or embedded features and monitor usage.",
        "example": "Deploy a Flask endpoint that returns churn risk for a customer ID.",
        "output": "Live AI feature, dashboard or automated workflow.",
    },
    {
        "title": "Feedback and Improvement",
        "icon": "fa-solid fa-arrows-rotate",
        "meaning": "Collect user feedback and retrain or refine the solution over time.",
        "why": "Real-world data changes, so models must be monitored and improved.",
        "process": "Track errors, gather feedback, refresh data and re-evaluate performance.",
        "example": "Retrain the churn model quarterly with new customer activity data.",
        "output": "Updated model version and improvement roadmap.",
    },
]

PROBLEM_SCOPING = [
    {
        "question": "Who are the stakeholders?",
        "answer": "Business owners, product teams, end users and data/engineering teams.",
        "icon": "fa-solid fa-users",
    },
    {
        "question": "What is the problem?",
        "answer": "Describe the exact challenge the AI system should solve in plain language.",
        "icon": "fa-solid fa-circle-question",
    },
    {
        "question": "Where does the problem occur?",
        "answer": "Identify the process, platform or workflow where the issue appears.",
        "icon": "fa-solid fa-location-dot",
    },
    {
        "question": "Why should it be solved?",
        "answer": "Explain the business impact such as cost savings, speed or better decisions.",
        "icon": "fa-solid fa-lightbulb",
    },
    {
        "question": "What is the measurable goal?",
        "answer": "Define success with metrics like accuracy, response time or revenue impact.",
        "icon": "fa-solid fa-bullseye",
    },
    {
        "question": "What are the constraints?",
        "answer": "Budget, timeline, privacy rules, compute limits and data availability.",
        "icon": "fa-solid fa-shield-halved",
    },
    {
        "question": "What data may be required?",
        "answer": "List structured, unstructured or labelled data needed for training or inference.",
        "icon": "fa-solid fa-table",
    },
]

FLASK_LEARNING = [
    {"title": "Flask App Creation", "icon": "fa-solid fa-flask", "description": "Initialize a Flask application instance and configure core settings."},
    {"title": "Routes", "icon": "fa-solid fa-route", "description": "Map URLs to Python functions that handle page requests and API calls."},
    {"title": "Templates", "icon": "fa-solid fa-file-code", "description": "Render dynamic HTML pages using Jinja template files."},
    {"title": "Static Files", "icon": "fa-solid fa-folder-open", "description": "Serve CSS, JavaScript, images and downloadable assets safely."},
    {"title": "Jinja", "icon": "fa-solid fa-code", "description": "Use loops, conditionals and variables to avoid repetitive HTML."},
    {"title": "Forms", "icon": "fa-solid fa-keyboard", "description": "Handle user input through HTML forms and Flask request objects."},
    {"title": "Development Server", "icon": "fa-solid fa-terminal", "description": "Run and test the application locally before deployment."},
]

DATA_CLEANING_STEPS = [
    {"title": "Loading Dataset", "icon": "fa-solid fa-file-import", "description": "Import CSV or Excel files into Pandas for inspection."},
    {"title": "Checking Missing Values", "icon": "fa-solid fa-circle-exclamation", "description": "Identify null values and decide whether to fill or remove them."},
    {"title": "Removing Duplicates", "icon": "fa-solid fa-clone", "description": "Drop repeated rows that could distort analysis."},
    {"title": "Correcting Data Types", "icon": "fa-solid fa-sliders", "description": "Convert columns to numeric, datetime or category types."},
    {"title": "Handling Outliers", "icon": "fa-solid fa-chart-simple", "description": "Detect extreme values that may skew charts or models."},
    {"title": "Preparing for Power BI", "icon": "fa-solid fa-chart-pie", "description": "Export a clean dataset ready for dashboard visualisation."},
]

GEMINI_SETUP_STEPS = [
    "Open Google AI Studio",
    "Sign in with a Google account",
    "Create or get an API key",
    "Store the key in a .env file",
    "Load it using environment variables",
    "Install the required package or use requests",
    "Send a test prompt",
    "Read the response",
    "Connect Gemini with Flask",
    "Handle API errors",
    "Protect sensitive keys",
    "Add .env to .gitignore",
]

GEMINI_SECURITY_POINTS = [
    "Never display a real API key",
    "Never commit .env to version control",
    "Never place the real key in HTML or JavaScript",
    "Use environment variables for secrets",
    "Use .env.example for documentation only",
    "Replace keys in screenshots with placeholders",
]

GEMINI_COMMON_ERRORS = [
    {"title": "Missing API Key", "description": "The application cannot authenticate because GEMINI_API_KEY is empty or unset."},
    {"title": "Wrong Environment Variable Name", "description": "The code reads a different variable name than the one stored in .env."},
    {"title": "Invalid Model Name", "description": "The requested Gemini model identifier is incorrect or unsupported."},
    {"title": "404 Model Not Found", "description": "The API endpoint or model version no longer exists or was mistyped."},
    {"title": "Network or DNS Errors", "description": "The server cannot reach Google's API due to connectivity issues."},
    {"title": "API Quota Errors", "description": "The project exceeded free-tier or billing limits for requests."},
    {"title": "JSON Response Errors", "description": "The response structure changed or parsing failed on unexpected content."},
    {"title": "Missing Python Package", "description": "Required libraries such as requests or python-dotenv are not installed."},
    {"title": "Exposed Secret Key", "description": "A real key was committed to GitHub, HTML or a public static folder."},
]

FAQFLOW_SCREENSHOTS = [
    {"filename": "faqflow_home.png", "title": "Home Page", "alt": "FAQFlow AI home page"},
    {"filename": "faqflow_dashboard.png", "title": "Company Dashboard", "alt": "FAQFlow AI dashboard"},
    {"filename": "faqflow_upload.png", "title": "Data Upload", "alt": "FAQFlow AI upload screen"},
    {"filename": "faqflow_chatbot.png", "title": "AI Chatbot", "alt": "FAQFlow AI chatbot interface"},
    {"filename": "faqflow_widget.png", "title": "Embed Widget", "alt": "FAQFlow AI website widget"},
    {"filename": "faqflow_queries.png", "title": "Query Analytics", "alt": "FAQFlow AI recent queries"},
]

ML_ALGORITHM_META = {
    "linear regression": {"library": "scikit-learn", "difficulty": "Beginner", "use_case": "Predict continuous numeric values", "description": "Models the relationship between features and a continuous target."},
    "lasso regression": {"library": "scikit-learn", "difficulty": "Intermediate", "use_case": "Regression with feature selection", "description": "Linear regression with L1 regularisation to reduce overfitting."},
    "ridge regression": {"library": "scikit-learn", "difficulty": "Intermediate", "use_case": "Regression with multicollinearity", "description": "Linear regression with L2 regularisation for stable coefficients."},
    "decision tree regressor": {"library": "scikit-learn", "difficulty": "Beginner", "use_case": "Non-linear regression patterns", "description": "Tree-based model that splits data into decision regions."},
    "random forest regressor": {"library": "scikit-learn", "difficulty": "Intermediate", "use_case": "Robust regression with many features", "description": "Ensemble of decision trees for stronger predictions."},
    "gradient boosting regressor": {"library": "scikit-learn", "difficulty": "Advanced", "use_case": "High-accuracy regression tasks", "description": "Boosted trees that correct errors from previous models."},
    "support vector regression": {"library": "scikit-learn", "difficulty": "Advanced", "use_case": "Complex non-linear regression", "description": "SVM adapted for continuous target prediction."},
    "xgboost regressor": {"library": "XGBoost", "difficulty": "Advanced", "use_case": "Competitive tabular regression", "description": "Gradient boosting implementation optimised for performance."},
    "logistic regression": {"library": "scikit-learn", "difficulty": "Beginner", "use_case": "Binary and multiclass classification", "description": "Predicts class probabilities using a sigmoid function."},
    "decision tree classifier": {"library": "scikit-learn", "difficulty": "Beginner", "use_case": "Interpretable classification rules", "description": "Tree splits that classify records into categories."},
    "random forest classification": {"library": "scikit-learn", "difficulty": "Intermediate", "use_case": "General-purpose classification", "description": "Ensemble of trees voting on the predicted class."},
    "gradient boosting classifier": {"library": "scikit-learn", "difficulty": "Advanced", "use_case": "High-performance classification", "description": "Sequential boosted trees for complex decision boundaries."},
    "naive bayes classification": {"library": "scikit-learn", "difficulty": "Beginner", "use_case": "Text and simple probabilistic classification", "description": "Fast probabilistic classifier based on Bayes theorem."},
    "k-nearest neighbors (knn) classification": {"library": "scikit-learn", "difficulty": "Beginner", "use_case": "Similarity-based classification", "description": "Classifies samples based on nearest training examples."},
    "support vector machine (svm)": {"library": "scikit-learn", "difficulty": "Advanced", "use_case": "High-dimensional classification", "description": "Finds optimal hyperplanes separating classes."},
    "xgboost classifier": {"library": "XGBoost", "difficulty": "Advanced", "use_case": "Structured data classification", "description": "Boosted trees for accurate class predictions."},
    "k-means clustering": {"library": "scikit-learn", "difficulty": "Beginner", "use_case": "Customer or pattern segmentation", "description": "Groups data into K clusters by minimising distance."},
    "dbscan": {"library": "scikit-learn", "difficulty": "Intermediate", "use_case": "Density-based cluster discovery", "description": "Finds clusters of varying shapes and marks noise points."},
    "hierarchical clustering": {"library": "scikit-learn", "difficulty": "Intermediate", "use_case": "Nested cluster exploration", "description": "Builds a hierarchy of clusters using linkage methods."},
    "apriori algorithm": {"library": "mlxtend", "difficulty": "Intermediate", "use_case": "Market basket analysis", "description": "Discovers frequent itemsets and association rules."},
    "fp-growth algorithm": {"library": "mlxtend", "difficulty": "Advanced", "use_case": "Large-scale association mining", "description": "Efficient frequent pattern mining without candidate generation."},
    "arima": {"library": "statsmodels", "difficulty": "Intermediate", "use_case": "Univariate time-series forecasting", "description": "Autoregressive integrated moving average model."},
    "sarima": {"library": "statsmodels", "difficulty": "Advanced", "use_case": "Seasonal forecasting", "description": "ARIMA extended with seasonal components."},
    "prophet": {"library": "Prophet", "difficulty": "Intermediate", "use_case": "Business time-series forecasting", "description": "Facebook Prophet model for trend and seasonality."},
    "lstm": {"library": "TensorFlow/Keras", "difficulty": "Advanced", "use_case": "Sequence and temporal prediction", "description": "Deep learning recurrent network for sequential data."},
    "collaborative filtering recommendation system": {"library": "scikit-learn", "difficulty": "Intermediate", "use_case": "User-item recommendation", "description": "Recommends items based on similar user behaviour."},
    "content-based recommendation system": {"library": "scikit-learn", "difficulty": "Intermediate", "use_case": "Feature-based recommendations", "description": "Recommends items similar to a user's preferences."},
    "matrix factorization using svd": {"library": "scikit-learn", "difficulty": "Advanced", "use_case": "Latent factor recommendations", "description": "Decomposes user-item matrix to discover hidden patterns."},
}


def is_valid_url(url):
    if not url or not isinstance(url, str):
        return False
    cleaned = url.strip()
    if not cleaned or cleaned.startswith("UPDATE_"):
        return False
    return cleaned.startswith("http://") or cleaned.startswith("https://")


def filename_to_title(filename):
    stem = Path(filename).stem
    stem = stem.replace("_", " ").replace("-", " ")
    return re.sub(r"\s+", " ", stem).strip().title()


def slugify(text):
    slug = text.lower().strip()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[\s_]+", "-", slug)
    return slug.strip("-")


def scan_web_scraping_projects(app_root):
    base = Path(app_root) / "static" / "documents" / "web_scraping"
    categories = []
    all_projects = []

    for folder_name, meta in SCRAPING_CATEGORY_META.items():
        folder_path = base / folder_name
        projects = []

        if folder_path.is_dir():
            for file_path in sorted(folder_path.iterdir()):
                if not file_path.is_file():
                    continue
                if file_path.suffix.lower() not in SUPPORTED_SCRAPING_EXTENSIONS:
                    continue

                relative_path = f"documents/web_scraping/{folder_name}/{file_path.name}"
                project = {
                    "title": filename_to_title(file_path.name),
                    "scraping_type": meta["type"],
                    "category_key": folder_name,
                    "path": relative_path,
                    "description": f"A {meta['type'].lower()} web scraping project documented in {file_path.suffix.upper().lstrip('.')}.",
                    "technologies": meta["technologies"],
                    "github_url": "",
                    "linkedin_url": "",
                    "dataset_url": "",
                    "live_url": "",
                    "notebook_url": "",
                }
                projects.append(project)
                all_projects.append(project)

        categories.append({
            **meta,
            "key": folder_name,
            "projects": projects,
            "has_projects": len(projects) > 0,
        })

    return categories, all_projects


def scan_powerbi_dashboards(app_root):
    folder = Path(app_root) / "static" / "dashboards" / "powerbi"
    image_folder = Path(app_root) / "static" / "images" / "powerbi"

    dashboards = []

    if not folder.exists():
        return dashboards

    pdf_files = sorted(folder.glob("*.pdf"), key=lambda x: x.name.lower())

    for index, pdf_path in enumerate(pdf_files, start=1):

        stem = pdf_path.stem.strip()

        if stem.lower() == "power bi":
            title = "Dashboard 1"

        elif re.fullmatch(r"power bi\s+\d+", stem, re.IGNORECASE):
            number = re.search(r"\d+", stem).group()
            title = f"Dashboard {number}"

        else:
            title = filename_to_title(pdf_path.name)

        preview_image = None

        if image_folder.exists():

            for ext in [".png", ".jpg", ".jpeg", ".webp"]:

                candidate = image_folder / f"{stem}{ext}"

                if candidate.exists():
                    preview_image = f"images/powerbi/{candidate.name}"
                    break

                candidate = image_folder / f"dashboard_{index}{ext}"

                if candidate.exists():
                    preview_image = f"images/powerbi/{candidate.name}"
                    break

        dashboards.append({

            "title": title,

            "category": "Business Analytics",

            "description": "Interactive Power BI dashboard exported for portfolio review.",

            "tools": [
                "Power BI",
                "DAX",
                "Excel/CSV"
            ],

            "path": f"dashboards/powerbi/{pdf_path.name}",

            "preview_image": preview_image

        })

    return dashboards


def _lookup_algorithm_meta(title):
    key = title.lower().strip()
    if key in ML_ALGORITHM_META:
        return ML_ALGORITHM_META[key]

    for meta_key, meta in ML_ALGORITHM_META.items():
        if meta_key in key or key in meta_key:
            return meta

    return {
        "library": "scikit-learn",
        "difficulty": "Intermediate",
        "use_case": "General machine-learning experimentation",
        "description": "Hands-on implementation and evaluation of this algorithm.",
    }


def scan_ml_notebooks(app_root):
    base = Path(app_root) / "static" / "notebooks" / "machine_learning"
    notebooks = []

    if not base.is_dir():
        return notebooks

    for category_dir in sorted(
        base.iterdir(),
        key=lambda path: path.name.lower()
    ):
        if not category_dir.is_dir():
            continue

        category_key = category_dir.name

        category_label = CATEGORY_LABELS.get(
            category_key,
            filename_to_title(category_key)
        )

        ipynb_files = {
            file.stem.lower(): file
            for file in category_dir.glob("*.ipynb")
        }

        html_files = {
            file.stem.lower(): file
            for file in category_dir.glob("*.html")
        }

        all_names = sorted(set(ipynb_files) | set(html_files))

        for stem_key in all_names:
            ipynb_path = ipynb_files.get(stem_key)
            html_path = html_files.get(stem_key)

            source_file = ipynb_path or html_path

            if source_file is None:
                continue

            title = filename_to_title(source_file.name)
            meta = _lookup_algorithm_meta(title)

            notebook_relative_path = None
            html_relative_path = None

            if ipynb_path is not None:
                notebook_relative_path = ipynb_path.relative_to(
                    Path(app_root) / "static"
                ).as_posix()

            if html_path is not None:
                html_relative_path = html_path.relative_to(
                    Path(app_root) / "static"
                ).as_posix()

            notebooks.append({
                "name": title,
                "slug": slugify(title),
                "category": category_label,
                "category_key": category_key,
                "description": meta["description"],
                "use_case": meta["use_case"],
                "difficulty": meta["difficulty"],
                "library": meta["library"],
                "notebook_path": notebook_relative_path,
                "html_path": html_relative_path,
                "dataset_note": (
                    "Dataset details are available inside the notebook."
                ),
            })

    return sorted(
        notebooks,
        key=lambda notebook: notebook["name"].lower()
    )

def scan_blogs(app_root):
    folder = Path(app_root) / "static" / "documents" / "blogs"
    blogs = []
    if not folder.is_dir():
        return blogs
    for file_path in sorted(folder.glob("*.pdf"), key=lambda p: p.name.lower()):
        relative_path = f"documents/blogs/{file_path.name}"
        title = filename_to_title(file_path.name)
        blogs.append({
            "title": title,
            "description": f"A technical blog about {title.lower()}.",
            "path": relative_path,
            "icon": "fa-solid fa-robot" if "grok" in title.lower() or "chatgpt" in title.lower() else "fa-solid fa-book-open"
        })
    return blogs


def resolve_faqflow_screenshots(app_root):
    image_dir = Path(app_root) / "static" / "images" / "projects" / "faqflow_ai"
    resolved = []

    for item in FAQFLOW_SCREENSHOTS:
        image_path = None
        if image_dir.is_dir():
            candidate = image_dir / item["filename"]
            if candidate.is_file():
                image_path = f"images/projects/faqflow_ai/{item['filename']}"

        resolved.append({**item, "path": image_path})

    return resolved
