from flask import Flask, render_template, request, redirect, session
from models import db, User
import os
import fitz

# ==========================
# OpenRouter API
# ==========================
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_OPENROUTER_API_KEY",
    base_url="https://openrouter.ai/api/v1",
)

MODEL_NAME = "openai/gpt-oss-20b"

# ==========================
# Flask App
# ==========================
app = Flask(__name__)

app.secret_key = "studybuddy_secret"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///studybuddy.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

UPLOAD_FOLDER = "pdf_files"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

db.init_app(app)

with app.app_context():
    db.create_all()

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# ==========================
# HOME
# ==========================
@app.route("/")
def home():
    return render_template("index.html")
try:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    summary = response.choices[0].message.content
    message = "✅ PDF Uploaded Successfully!"

except Exception as e:
    message = f"AI Error: {e}"
try:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content

except Exception as e:
    answer = f"AI Error: {e}"
try:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    quiz = response.choices[0].message.content

except Exception as e:
    quiz = f"AI Error: {e}"
try:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    text = response.choices[0].message.content

    cards = text.split("Flashcard")

    for card in cards:
        if "Q:" in card and "A:" in card:
            flashcard.append(card.strip())

except Exception as e:
    flashcards = [f"AI Error: {e}"]

