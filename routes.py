from flask import abort, redirect, render_template, request, session
from app import app
from db import db
import users
import secrets 

@app.route("/")
def index():
    session["quote"] = f'"{users.new_quote()}"'
    return render_template("index.html",error = False)

@app.route("/login",methods=["POST"])
def login():
    value = users.login()
    session["csrf_token"] = secrets.token_hex(16)
    if value == "not_user":
        return render_template("index.html", error = "Incorrect username")
    if value == True:
        return render_template("index.html",error=False)
    else:
        return render_template("index.html", error ="Incorrect  password")
@app.route("/signin",methods=["POST"])
def signin():
    if users.register() == 1:
        return render_template("index.html",signup =True)
    else:
        return render_template("index.html",error="Something went wrong")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/form/cardio")
def form_cardio():
    return render_template("form/cardio.html")

@app.route("/form/gym")
def form_gym():
    return render_template("form/gym.html")

@app.route("/choice")
def choice():
    try:
        if len(session["username"]) > 0:
            return render_template("choice.html")
        return render_template("choice.html")
    except:
        return render_template("index.html", error="You need to login to continue")

@app.route("/addexercise",methods=["POST"])
def addexercise():
    value = users.add_gym()
    if value == False :
        return render_template("index.html", added=True)
    else:
        return render_template("form/gym.html", exercises=value)
@app.route("/addcardio",methods=["POST"])
def addcardio():
    value = users.add_cardio()
    if value == False :
        return render_template("index.html", added=True)
    else:
        return render_template("form/cardio.html", exercises=value)


@app.route("/profile")
def profile():
    #first we get the visit id.
    id = session["user_id"]
    max_list = users.find_max(id)
    tuple = users.show_exercises(id)
    allexercises , allcardio = tuple
    return render_template("profile.html", allexercises=allexercises, allcardio=allcardio, max_list=max_list)

@app.route("/admin")
def admin():
    user_id = session.get("user_id")
    #A5
    is_admin = request.args.get("is_admin") 
    #is_admin = session.get("admin")
    return render_template(
        "admin.html",
        is_admin=is_admin,
    )

@app.route("/add_quote")
def add_quote():
    return render_template("add_quote.html")

@app.route("/insert_quote", methods = ["POST"])
def insert_quote():
    boolean = users.add_quote()
    if boolean is True:
        return render_template("profile.html", success = True)
    else:
        return render_template("profile.html", fail =True)
        