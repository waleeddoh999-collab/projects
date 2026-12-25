import os
from datetime import datetime
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required
from datetime import datetime


# Configure application
app = Flask(__name__)


# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


db = SQL("sqlite:///todolist.db")


@app.route("/login", methods=['GET', 'POST'])
def login():
    session.clear()
    if request.method == "POST":
        if not request.form.get("username"):
            return apology("must provide username")
        elif not request.form.get("password"):
            return apology("must provide password")
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password")

        session["user_id"] = rows[0]["id"]

        return redirect("/")

    else:
        return render_template("login.html")


@app.route("/logout", methods=['GET', 'POST'])
def logout():

    session.clear()

    return redirect("/")


@app.route("/register", methods=['GET', 'POST'])
def register():
    """Register user"""
    if request.method == "POST":
        users = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))
        if not request.form.get("username"):
            return apology("Enter a username")
        elif not request.form.get("password"):
            return apology("Enter a password")
        elif request.form.get("password") != request.form.get("confirmation"):
            return apology("Passwords are not the same")
        elif len(users) == 1:
            return apology("Please Enter a new username")
        elif len(request.form.get("password")) < 6:
            return apology("Please lengthen this password to 6 characters or more ")

        db.execute("insert into users (username,hash) values (?,?) ", request.form.get(
            "username"), generate_password_hash(request.form.get("password")))

        return render_template("login.html")
    else:
        return render_template("register.html")


@app.route("/", methods=['GET', 'POST'])
@login_required
def index():
    search = request.args.get("search")

    if search:
        tasks = db.execute(
            "SELECT * FROM tasks WHERE title LIKE ? and   user_id = ? ORDER BY  id DESC",
            "%" + search + "%", session["user_id"]
        )
    else:
        tasks = db.execute(
            "SELECT * FROM tasks WHERE user_id = ? ORDER BY status DESC , deadline  DESC", session["user_id"])


# Calculate remaining days from today to deadline (implemented with ChatGPT assistance)
    today = datetime.now().date()
    for task in tasks:
        task["deadline"] = datetime.strptime(task["deadline"], "%Y-%m-%d")
        task["created_at"] = datetime.strptime(task["created_at"], "%Y-%m-%d %H:%M:%S")
        task["remaining_days"] = (task["deadline"].date() - today).days

    return render_template("index.html", tasks=tasks)


@app.route("/changepass", methods=["GET", "POST"])
@login_required
def password():
    if request.method == "POST":
        users = db.execute("SELECT * FROM users WHERE id = ?", session["user_id"])
        if not request.form.get("firstpass"):
            return apology("missing password")
        elif not request.form.get("password"):
            return apology("missing password")
        elif not request.form.get("password2"):
            return apology("missing password")
        elif request.form.get("password2") != request.form.get("password"):
            return apology("differnt passwords")
        elif not check_password_hash(users[0]["hash"], request.form.get("firstpass")):
            return apology("invalid password")
        db.execute("update users set hash = ? where id = ?", generate_password_hash(
            request.form.get("password")), session["user_id"])
        flash("Password changed")
        return redirect("/profile")

    return render_template("pass.html")


@app.route("/addtask", methods=['GET', 'POST'])
@login_required
def add():
    if request.method == "POST":
        if not request.form.get("title") or not request.form.get("status") or not request.form.get("deadline"):
            return apology("missing field")
        elif datetime.strptime(request.form.get("deadline"), "%Y-%m-%d").date() < datetime.now().date():
            return apology("Deadline cannot be in the past")

        db.execute("INSERT INTO tasks (user_id, title, description, status, deadline) VALUES (?, ?, ?, ?, ?)", session["user_id"], request.form.get(
            "title"), request.form.get("description"), request.form.get("status"), request.form.get("deadline"))
        flash("Added")
        return redirect("/")

    return render_template("addtask.html")


@app.route("/delete", methods=['GET', 'POST'])
@login_required
def delete():
    db.execute("delete from tasks where user_id = ? and id = ?",
               session["user_id"], request.form.get("id"))
    return redirect("/")


@app.route("/done", methods=['GET', 'POST'])
@login_required
def done():

    db.execute("update tasks set status = ? where user_id = ? and id = ?",
               "done", session["user_id"], request.form.get("id"))
    return redirect("/")


@app.route("/edit", methods=['GET', 'POST'])
@login_required
def edit():
    task_id = request.args.get("id")
    if request.method == "POST":
        if not request.form.get("title") or not request.form.get("status") or not request.form.get("deadline"):
            return apology("missing field")
        elif datetime.strptime(request.form.get("deadline"), "%Y-%m-%d").date() < datetime.now().date():
            return apology("Deadline cannot be in the past")

        db.execute("""
            UPDATE tasks
            SET title=?, description=?, deadline=?, status=?
            WHERE user_id=? AND id=?
        """,
                   request.form.get("title"),
                   request.form.get("description"),
                   request.form.get("deadline"),
                   request.form.get("status"),
                   session["user_id"],
                   task_id
                   )

        return redirect("/")

    task = db.execute("SELECT * FROM tasks WHERE user_id = ? and id = ?",
                      session["user_id"], task_id)[0]

    return render_template("edit.html", task=task)


@app.route("/profile")
@login_required
def profile():
    user = db.execute("SELECT * FROM users WHERE id = ?", session["user_id"])[0]
    tasks = db.execute("SELECT COUNT(*) AS c FROM tasks WHERE user_id = ?", session["user_id"])[0]

    return render_template(
        "profile.html",
        username=user["username"],
        user_id=session["user_id"],
        tasks_count=tasks["c"]
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/detail", methods=['GET', 'POST'])
@login_required
def detail():
    task = db.execute("SELECT * FROM tasks WHERE user_id = ? and id = ?",
                      session["user_id"], request.form.get("task_id"))[0]

    return render_template("detail.html", task=task)
