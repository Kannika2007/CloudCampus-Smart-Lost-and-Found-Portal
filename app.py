
from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

DATABASE = os.path.join(app.root_path, "cloudcampus.db")


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            report_id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_type TEXT NOT NULL,
            item_name TEXT NOT NULL,
            category TEXT NOT NULL,
            colour TEXT,
            location TEXT NOT NULL,
            item_date TEXT NOT NULL,
            description TEXT
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/lost", methods=["GET", "POST"])
def lost():
    if request.method == "POST":
        item_name = request.form.get("item_name")
        category = request.form.get("category")
        colour = request.form.get("colour")
        location = request.form.get("location")
        item_date = request.form.get("item_date")
        description = request.form.get("description")

        conn = get_db_connection()
        conn.execute("""
            INSERT INTO reports
            (item_type, item_name, category, colour,
             location, item_date, description)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            "Lost", item_name, category, colour,
            location, item_date, description
        ))
        conn.commit()
        conn.close()

        return redirect(url_for("reports"))

    return render_template("lost.html")


@app.route("/found", methods=["GET", "POST"])
def found():
    if request.method == "POST":
        item_name = request.form.get("item_name")
        category = request.form.get("category")
        colour = request.form.get("colour")
        location = request.form.get("location")
        item_date = request.form.get("item_date")
        description = request.form.get("description")

        conn = get_db_connection()
        conn.execute("""
            INSERT INTO reports
            (item_type, item_name, category, colour,
             location, item_date, description)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            "Found", item_name, category, colour,
            location, item_date, description
        ))
        conn.commit()
        conn.close()

        return redirect(url_for("reports"))

    return render_template("found.html")


@app.route("/reports")
def reports():
    conn = get_db_connection()

    all_reports = conn.execute(
        "SELECT * FROM reports ORDER BY report_id DESC"
    ).fetchall()

    conn.close()

    return render_template("reports.html", reports=all_reports)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)