
from flask import Flask, render_template, request, redirect, session
import sqlite3
def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        password TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS opportunities (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        category TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

app = Flask(__name__)
init_db()

app.secret_key = "super_secret_key"


def get_db_connection():

    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row

    return conn


@app.route("/")
def home():

    conn = get_db_connection()

    opportunities = conn.execute(
        "SELECT * FROM opportunities ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        opportunities=opportunities
    )


# REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()

        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, password)
        ).fetchone()

        conn.close()

        if user:

            session["user_id"] = user["id"]
            session["username"] = user["username"]

            return redirect("/dashboard")

        else:
            return "Invalid username or password"

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    return render_template(
        "dashboard.html",
        username=session["username"]
    )




# CREATE POST
@app.route("/create-post", methods=["GET", "POST"])
def create_post():

    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":

        title = request.form["title"]
        company = request.form["company"]
        description = request.form["description"]
        deadline = request.form["deadline"]
        category = request.form["category"]

        conn = get_db_connection()

        conn.execute(
            """
            INSERT INTO opportunities
            (
                title,
                company,
                description,
                deadline,
                category,
                user_id
            )

            VALUES (?, ?, ?, ?, ?, ?)
            """,

            (
                title,
                company,
                description,
                deadline,
                category,
                session["user_id"]
            )
        )

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("create_post.html")


# LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)