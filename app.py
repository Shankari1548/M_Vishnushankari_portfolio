import os
import re
import sqlite3
from pathlib import Path

from flask import Flask, abort, jsonify, request, send_from_directory


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = Path(
    os.environ.get("CONTACT_DATABASE", BASE_DIR / "instance" / "contact_messages.sqlite3")
)
PUBLIC_FILES = {"style.css", "script.js", "profile.jpeg", "VISHNUSHANKARI_BE_CSE.pdf"}

app = Flask(__name__, static_folder=None)


def get_connection():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS contact_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


initialize_database()


@app.get("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/api/health")
def health():
    return jsonify(status="ok")


@app.post("/api/contact")
def create_contact_message():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Send the form as JSON."), 400

    name = data.get("name")
    email = data.get("email")
    message = data.get("message")
    if not all(isinstance(value, str) for value in (name, email, message)):
        return jsonify(error="Name, email, and message must be text."), 400

    name = name.strip()
    email = email.strip()
    message = message.strip()

    if not name or len(name) > 100:
        return jsonify(error="Enter a name of 1 to 100 characters."), 400
    if len(email) > 254 or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return jsonify(error="Enter a valid email address."), 400
    if not message or len(message) > 5000:
        return jsonify(error="Enter a message of 1 to 5000 characters."), 400

    with get_connection() as connection:
        connection.execute(
            "INSERT INTO contact_messages (name, email, message) VALUES (?, ?, ?)",
            (name, email, message),
        )

    return jsonify(message="Thanks for reaching out. Your message has been received."), 201


@app.get("/<path:filename>")
def public_file(filename):
    if filename not in PUBLIC_FILES:
        abort(404)
    return send_from_directory(BASE_DIR, filename)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)