# app.py — Smart Copilot Flask Backend with SQLite Database
# Run: python app.py
# Open: http://localhost:5000

from flask import Flask, request, jsonify, send_from_directory
import os
import random
import sqlite3
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH  = os.path.join(BASE_DIR, "smartcopilot.db")

app = Flask(__name__)

# ── DATABASE SETUP ────────────────────────────────────────────────────────────

def get_db():
    """Get a database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Create tables if they don't exist."""
    conn = get_db()
    cursor = conn.cursor()

    # Table 1: Store each interview session
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sessions (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            job_type    TEXT    NOT NULL,
            started_at  TEXT    NOT NULL,
            ended_at    TEXT,
            total_q     INTEGER DEFAULT 0
        )
    ''')

    # Table 2: Store each question + answer in a session
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS answers (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id  INTEGER NOT NULL,
            question    TEXT    NOT NULL,
            answer      TEXT    NOT NULL,
            quality     TEXT    NOT NULL,
            asked_at    TEXT    NOT NULL,
            FOREIGN KEY (session_id) REFERENCES sessions(id)
        )
    ''')

    # Table 3: Store resume analysis results
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS resume_scans (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            skills      TEXT    NOT NULL,
            total       INTEGER NOT NULL,
            scanned_at  TEXT    NOT NULL
        )
    ''')

    conn.commit()
    conn.close()
    print("✅ Database initialized — smartcopilot.db ready!")

# ── SERVE FRONTEND FILES ──────────────────────────────────────────────────────

@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")

@app.route("/main.css")
def css():
    return send_from_directory(BASE_DIR, "main.css")

@app.route("/script.js")
def js():
    return send_from_directory(BASE_DIR, "script.js")

@app.route("/assets/<path:filename>")
def assets(filename):
    return send_from_directory(os.path.join(BASE_DIR, "assets"), filename)

# ── SESSION ROUTES ────────────────────────────────────────────────────────────

@app.route("/session/start", methods=["POST"])
def start_session():
    """Create a new interview session in DB."""
    data     = request.get_json()
    job_type = data.get("job_type", "general")
    conn     = get_db()
    cursor   = conn.cursor()
    cursor.execute(
        "INSERT INTO sessions (job_type, started_at) VALUES (?, ?)",
        (job_type, datetime.now().isoformat())
    )
    session_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return jsonify({"session_id": session_id, "job_type": job_type})

@app.route("/session/end", methods=["POST"])
def end_session():
    """Mark session as ended and save total questions."""
    data       = request.get_json()
    session_id = data.get("session_id")
    total_q    = data.get("total_q", 0)
    conn       = get_db()
    conn.execute(
        "UPDATE sessions SET ended_at = ?, total_q = ? WHERE id = ?",
        (datetime.now().isoformat(), total_q, session_id)
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "Session ended", "session_id": session_id})

@app.route("/session/history", methods=["GET"])
def session_history():
    """Get last 10 interview sessions."""
    conn    = get_db()
    cursor  = conn.cursor()
    cursor.execute("SELECT * FROM sessions ORDER BY id DESC LIMIT 10")
    rows    = cursor.fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

# ── ANSWER SAVE ROUTE ─────────────────────────────────────────────────────────

@app.route("/answer/save", methods=["POST"])
def save_answer():
    """Save a question-answer pair to DB."""
    data       = request.get_json()
    session_id = data.get("session_id")
    question   = data.get("question", "")
    answer     = data.get("answer", "")
    quality    = data.get("quality", "unknown")
    conn       = get_db()
    conn.execute(
        "INSERT INTO answers (session_id, question, answer, quality, asked_at) VALUES (?, ?, ?, ?, ?)",
        (session_id, question, answer, quality, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "Saved"})

@app.route("/answer/history/<int:session_id>", methods=["GET"])
def answer_history(session_id):
    """Get all answers for a session."""
    conn   = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM answers WHERE session_id = ?", (session_id,))
    rows   = cursor.fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

# ── RESUME ANALYZER ───────────────────────────────────────────────────────────

KNOWN_SKILLS = [
    "python", "java", "javascript", "c++", "c", "sql", "r", "html", "css",
    "pandas", "numpy", "matplotlib", "seaborn", "excel", "power bi",
    "tableau", "mysql", "postgresql", "mongodb",
    "machine learning", "deep learning", "scikit-learn", "tensorflow", "keras",
    "flask", "django", "react", "node.js", "git", "github", "linux",
    "communication", "teamwork", "leadership", "problem solving", "data analysis",
]

@app.route("/analyze_resume", methods=["POST"])
def analyze_resume():
    data        = request.get_json()
    resume_text = data.get("resume", "").lower()
    found       = [s.title() for s in KNOWN_SKILLS if s in resume_text]
    if not found:
        found = ["No recognizable skills found — try adding more detail!"]

    # Save scan to DB
    conn = get_db()
    conn.execute(
        "INSERT INTO resume_scans (skills, total, scanned_at) VALUES (?, ?, ?)",
        (", ".join(found), len(found), datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

    return jsonify({"skills": found, "total": len(found)})

# ── CHAT / INTERVIEW ──────────────────────────────────────────────────────────

QUESTION_BANK = {
    "data analyst": [
        "What is the difference between supervised and unsupervised learning?",
        "How do you handle missing data in a dataset?",
        "Explain the difference between a JOIN and a UNION in SQL.",
        "What tools have you used for data visualization?",
        "Walk me through your data cleaning process.",
        "What is a p-value and why is it important?",
        "Explain what an outlier is and how you would handle it.",
    ],
    "software engineer": [
        "What is SDLC and what are its phases?",
        "Explain the difference between OOP and procedural programming.",
        "What is a REST API?",
        "What is version control and why is it important?",
        "Explain the concept of Big O notation.",
    ],
    "general": [
        "Tell me about yourself.",
        "What are your strengths and weaknesses?",
        "Where do you see yourself in 5 years?",
        "Why do you want this job?",
        "Tell me about a challenge you overcame.",
    ],
}

@app.route("/chat", methods=["POST"])
def chat():
    data         = request.get_json()
    user_message = data.get("message", "").strip()
    if not user_message:
        return jsonify({"reply": "Please type something!"})

    lower = user_message.lower()

    if any(g in lower for g in ["hello", "hi", "hey", "start"]):
        reply = ("Hello! Welcome to Smart Copilot! "
                 "Tell me the role — Data Analyst, Software Engineer, or General?")
    elif "data analyst" in lower or "data" in lower:
        reply = f"Great! ❓ {random.choice(QUESTION_BANK['data analyst'])}"
    elif "software" in lower or "engineer" in lower:
        reply = f"Alright! ❓ {random.choice(QUESTION_BANK['software engineer'])}"
    elif "general" in lower or "hr" in lower:
        reply = f"Let's go! ❓ {random.choice(QUESTION_BANK['general'])}"
    elif len(user_message) > 20:
        reply = f"Noted. Next — ❓ {random.choice(QUESTION_BANK['general'])}"
    else:
        reply = "Tell me the role: Data Analyst, Software Engineer, or General."

    return jsonify({"reply": reply})

# ── RUN ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    init_db()   # Create tables on startup
    print("\n✅ Smart Copilot running!")
    print("🌐 Open: http://localhost:5000\n")
    app.run(debug=True, port=5000)