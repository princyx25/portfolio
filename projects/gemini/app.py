import os
from dotenv import load_dotenv
import requests
import pandas as pd
from flask import Flask, render_template, request

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    "gemini-flash-latest:generateContent"
)


def ask_gemini(question, csv_context):
    if not GEMINI_API_KEY or GEMINI_API_KEY == "YOUR_GEMINI_API_KEY":
        return "Gemini API key was not found."

    prompt = f"""
You are a helpful data assistant.

Here is the summary of a CSV dataset uploaded by the user:

{csv_context}

Based on the above summary, answer the following question:

{question}
"""

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    params = {"key": GEMINI_API_KEY}

    try:
        response = requests.post(
            GEMINI_URL,
            params=params,
            json=payload,
            timeout=60
        )

        if response.status_code != 200:
            return (
                f"Gemini API error ({response.status_code}): "
                f"{response.text}"
            )

        data = response.json()

        answer = data["candidates"][0]["content"]["parts"][0]["text"]
        return answer

    except requests.exceptions.RequestException as error:
        return f"Network error: {error}"

    except (KeyError, IndexError, TypeError):
        return "Sorry, I couldn't understand the response from the Gemini API."


def summarize_csv(filepath):
    """
    Reads the CSV and builds a short text summary that is sent to Gemini.
    """

    df = pd.read_csv(filepath)

    if df.empty:
        return "The uploaded CSV file is empty."

    numeric_columns = df.select_dtypes(include="number")

    if numeric_columns.empty:
        statistics = "No numeric columns are present."
    else:
        statistics = numeric_columns.describe().to_string()

    summary = f"""
Number of rows: {df.shape[0]}
Number of columns: {df.shape[1]}

Column names:
{list(df.columns)}

First 5 rows:
{df.head().to_string(index=False)}

Basic statistics for numeric columns:
{statistics}
"""

    return summary


@app.route("/", methods=["GET"])
def home():
    """Shows the main upload and question page."""

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        "latest.csv"
    )

    return render_template(
        "index.html",
        answer=None,
        csv_uploaded=os.path.exists(filepath)
    )


@app.route("/upload", methods=["POST"])
def upload():
    """Handles the CSV file upload."""

    # Use Flask request here, not requests
    file = request.files.get("csv_file")

    if not file or file.filename == "":
        return render_template(
            "index.html",
            csv_uploaded=False,
            error="Please choose a CSV file to upload."
        )

    if not file.filename.lower().endswith(".csv"):
        return render_template(
            "index.html",
            csv_uploaded=False,
            error="Please upload only a CSV file."
        )

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        "latest.csv"
    )

    try:
        file.save(filepath)

        # Check whether the uploaded file is a valid CSV
        summarize_csv(filepath)

    except Exception as error:
        if os.path.exists(filepath):
            os.remove(filepath)

        return render_template(
            "index.html",
            csv_uploaded=False,
            error=f"Unable to read CSV file: {error}"
        )

    return render_template(
        "index.html",
        csv_uploaded=True,
        filename=file.filename,
        message="CSV uploaded successfully."
    )


@app.route("/ask", methods=["POST"])
def ask():
    """Handles the question submission."""

    # Use Flask request here, not requests
    question = request.form.get("question", "").strip()

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        "latest.csv"
    )

    if not question:
        return render_template(
            "index.html",
            csv_uploaded=True,
            error="Please enter a question."
        )

    if not os.path.exists(filepath):
        return render_template(
            "index.html",
            csv_uploaded=False,
            error="No CSV file found. Please upload a CSV first."
        )

    try:
        csv_context = summarize_csv(filepath)
        answer = ask_gemini(question, csv_context)

    except Exception as error:
        return render_template(
            "index.html",
            csv_uploaded=True,
            error=f"Error reading the CSV file: {error}"
        )

    return render_template(
        "index.html",
        answer=answer,
        csv_uploaded=True,
        question=question
    )


if __name__ == "__main__":
    app.run(debug=True)