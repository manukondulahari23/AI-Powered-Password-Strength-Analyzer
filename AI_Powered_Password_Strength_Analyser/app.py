import os
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, jsonify, render_template, request

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database" / "analysis_history.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "dev-only-change-this")


def init_db():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                score INTEGER NOT NULL,
                strength TEXT NOT NULL
            )
        """)
        conn.commit()


def analyse_password(password: str):
    """Analyse locally. The password itself is never stored or sent to an API."""
    score = 0
    tips = []

    length = len(password)
    if length >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters.")
    if length >= 12:
        score += 1
    else:
        tips.append("Aim for 12 or more characters.")
    if re.search(r"[a-z]", password):
        score += 1
    else:
        tips.append("Add lowercase letters.")
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        tips.append("Add uppercase letters.")
    if re.search(r"\d", password):
        score += 1
    else:
        tips.append("Include at least one number.")
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        tips.append("Include a symbol, such as !, @, or #.")

    common = {"password", "password123", "12345678", "qwerty123", "admin123"}
    if password.lower() in common:
        score = min(score, 1)
        tips.insert(0, "Avoid common or easily guessed passwords.")

    if length < 8:
        strength = "Very Weak"
    elif score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    if not tips:
        tips = ["Good work. Keep this password unique to one account."]

    return {"score": score, "max_score": 6, "strength": strength, "tips": tips}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/analyse", methods=["POST"])
def analyse():
    data = request.get_json(silent=True) or {}
    password = data.get("password", "")
    if not isinstance(password, str):
        return jsonify({"error": "Invalid password input."}), 400
    if len(password) > 256:
        return jsonify({"error": "Please enter a password with 256 characters or fewer."}), 400

    result = analyse_password(password)

    # Store only the score and strength label. Never store the password.
    init_db()
    with sqlite3.connect(DATABASE) as conn:
        conn.execute(
            "INSERT INTO analysis_history (created_at, score, strength) VALUES (?, ?, ?)",
            (datetime.now(timezone.utc).isoformat(), result["score"], result["strength"])
        )
        conn.commit()

    return jsonify(result)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


init_db()

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
