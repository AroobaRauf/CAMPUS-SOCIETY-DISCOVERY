from flask import Flask, render_template, request, redirect, url_for
from backend.auth import register_user, user_exists, login_user
from backend.recommendation import generate_recommendation, save_history, get_history
from backend.societies import get_all_societies, get_society_by_id

app = Flask(__name__)

# ---------------- HOME ----------------
@app.route("/")
def index():
    return render_template("index.html")


# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""
    if request.method == "POST":
        name = request.form["name"]
        reg_no = request.form["reg_no"]
        password = request.form["password"]
        confirm = request.form["confirm"]

        if password != confirm:
            message = "Passwords do not match"
        elif user_exists(reg_no):
            message = "User already registered"
        else:
            register_user(name, reg_no, password)
            return redirect(url_for("login"))

    return render_template("register.html", message=message)


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        reg_no = request.form["reg_no"]
        password = request.form["password"]

        if login_user(reg_no, password):
            return redirect(url_for("dashboard"))
        else:
            message = "Invalid Registration Number or Password"

    return render_template("login.html", message=message)

import os

def get_username():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, 'data', 'users.txt')

    with open(file_path, 'r') as file:
        return file.read().split(",")[0]




# ---------------- DASHBOARD ----------------
from flask import render_template

@app.route("/dashboard")
def dashboard():
    username = get_username()
    return render_template(
        "dashboard.html",
        username=username
    )



# ---------------- SOCIETIES ----------------
@app.route("/societies")
def societies():
    data = get_all_societies()
    return render_template("societies.html", societies=data)


# ---------------- SOCIETY DETAIL ----------------


@app.route("/society/<int:sid>")
def society_detail(sid):
    society = get_society_by_id(sid)
    return render_template("society_detail.html", society=society)



# ---------------- INTEREST FORM ----------------
@app.route("/interest")
def interest_form():
    return render_template("interest_form.html")


# ---------------- RECOMMENDATION ----------------
@app.route("/recommendation", methods=["POST"])
def recommendation():
    goal = request.form.get("goal")
    time = request.form.get("time")
    interests = request.form.getlist("interests")  # IMPORTANT

    results = generate_recommendation(goal, interests, time)

    top = results[0]
    save_history(top["name"], top["score"])

    return render_template("recommendation_results.html", results=results)



# ---------------- SETTINGS ----------------
@app.route("/settings")
def settings():
    history = get_history()
    return render_template("settings.html", history=history)


# ---------------- COMPARISON ----------------
@app.route("/comparison")
def comparison():
    return render_template("society_comparison.html")






# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
