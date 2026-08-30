"""Excellence Education Center Uganda - Flask web application.

Serves the marketing site (nursery -> university, adult, tertiary and
executive career programs) and a small API backed by SQLite for
admission enquiries and the contact form.
"""
import os
import re
import sqlite3
from datetime import datetime

from flask import Flask, g, jsonify, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data.db")

app = Flask(__name__)

PROGRAMS = [
    {
        "slug": "nursery",
        "title": "Nursery & Kindergarten",
        "age": "2 - 5 years",
        "icon": "🧸",
        "summary": "A nurturing, montessori-inspired foundation that builds curiosity, "
                   "language, numeracy and social skills through play-based learning.",
        "highlights": ["Montessori-inspired curriculum", "Low teacher-to-child ratio",
                       "Music, art & phonics", "Safe, secure campus with CCTV"],
    },
    {
        "slug": "primary",
        "title": "Primary School",
        "age": "6 - 12 years (P1 - P7)",
        "icon": "📘",
        "summary": "Uganda NCDC-aligned curriculum enriched with coding, financial literacy "
                   "and leadership clubs to prepare confident PLE candidates.",
        "highlights": ["NCDC thematic & competency curriculum", "Coding & robotics club",
                       "Debate & leadership program", "PLE excellence coaching"],
    },
    {
        "slug": "secondary",
        "title": "Secondary School (O & A Level)",
        "age": "13 - 19 years (S1 - S6)",
        "icon": "🎓",
        "summary": "UNEB O-Level and A-Level tuition with career-track subject combinations, "
                   "STEM labs and university placement counselling.",
        "highlights": ["UNEB O & A Level curriculum", "STEM & ICT laboratories",
                       "University/career counselling", "Cambridge subsidiary option"],
    },
    {
        "slug": "tertiary",
        "title": "Tertiary & Vocational Institutions",
        "age": "18+ years",
        "icon": "🛠️",
        "summary": "Diploma and certificate programs in business, ICT, engineering, "
                   "hospitality and health sciences accredited for the job market.",
        "highlights": ["Diplomas & certificates", "Industry attachments/internships",
                       "Modern trade & ICT workshops", "Flexible evening classes"],
    },
    {
        "slug": "university",
        "title": "University Pathway Programs",
        "age": "18+ years",
        "icon": "🏛️",
        "summary": "Foundation and pre-university programs plus partnerships with local and "
                   "international universities for degree progression.",
        "highlights": ["University foundation year", "Local & international partner universities",
                       "Scholarship & visa guidance", "Research & thesis mentorship"],
    },
    {
        "slug": "adult",
        "title": "Adult & Continuing Education",
        "age": "18+ years",
        "icon": "📖",
        "summary": "Functional literacy, second-chance secondary completion and professional "
                   "upskilling classes designed around working adults' schedules.",
        "highlights": ["Weekend & evening classes", "Functional adult literacy",
                       "Second-chance UNEB completion", "Digital & financial literacy"],
    },
    {
        "slug": "executive",
        "title": "Executive & Career Institutes (High Net-Worth Track)",
        "age": "25+ years / Professionals",
        "icon": "💼",
        "summary": "Bespoke executive education for entrepreneurs, professionals and family "
                   "offices: leadership, wealth management, governance and global exposure.",
        "highlights": ["Executive leadership & MBA prep", "Wealth & estate management",
                       "Private mentorship & concierge advising", "International exchange trips"],
    },
]


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    with sqlite3.connect(DB_PATH) as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS enquiries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT,
                program TEXT,
                message TEXT,
                created_at TEXT NOT NULL
            )
            """
        )
        db.commit()


EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@app.route("/")
def home():
    return render_template("index.html", programs=PROGRAMS)


@app.route("/programs")
def programs():
    return render_template("programs.html", programs=PROGRAMS)


@app.route("/programs/<slug>")
def program_detail(slug):
    program = next((p for p in PROGRAMS if p["slug"] == slug), None)
    if program is None:
        return render_template("404.html"), 404
    return render_template("program_detail.html", program=program)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/admissions")
def admissions():
    return render_template("admissions.html", programs=PROGRAMS)


@app.route("/contact")
def contact():
    return render_template("contact.html", programs=PROGRAMS)


@app.route("/api/enquiries", methods=["POST"])
def create_enquiry():
    data = request.get_json(silent=True) or request.form
    full_name = (data.get("full_name") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    program = (data.get("program") or "").strip()
    message = (data.get("message") or "").strip()

    errors = {}
    if len(full_name) < 2:
        errors["full_name"] = "Please enter your full name."
    if not EMAIL_RE.match(email):
        errors["email"] = "Please enter a valid email address."
    if len(message) < 5:
        errors["message"] = "Please tell us a bit more (min 5 characters)."

    if errors:
        return jsonify({"ok": False, "errors": errors}), 400

    db = get_db()
    db.execute(
        "INSERT INTO enquiries (full_name, email, phone, program, message, created_at) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (full_name, email, phone, program, message, datetime.utcnow().isoformat()),
    )
    db.commit()
    return jsonify({"ok": True, "message": "Thank you! Our admissions team will contact you shortly."})


@app.route("/api/enquiries", methods=["GET"])
def list_enquiries():
    db = get_db()
    rows = db.execute("SELECT * FROM enquiries ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])


@app.context_processor
def inject_globals():
    return {"current_year": datetime.utcnow().year}


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
