from flask import Flask, render_template, request, redirect, session, flash
import sqlite3
from flask_bcrypt import Bcrypt
from database import init_db

app = Flask(__name__)
app.secret_key = "secureloginproject"

bcrypt = Bcrypt(app)

init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET","POST"])
def register():

    if request.method=="POST":

        username=request.form["username"]
        email=request.form["email"]
        password=request.form["password"]

        hashed_password=bcrypt.generate_password_hash(password).decode("utf-8")

        conn=sqlite3.connect("database/users.db")
        cursor=conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users(username,email,password) VALUES(?,?,?)",
                (username,email,hashed_password)
            )
            conn.commit()

            flash("Registration Successful","success")

            return redirect("/login")

        except:

            flash("Username or Email Already Exists","danger")

        conn.close()

    return render_template("register.html")


@app.route("/login",methods=["GET","POST"])
def login():

    if request.method=="POST":

        email=request.form["email"]
        password=request.form["password"]

        conn=sqlite3.connect("database/users.db")
        cursor=conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        user=cursor.fetchone()

        conn.close()

        if user:

            if bcrypt.check_password_hash(user[3],password):

                session["user"]=user[1]

                return redirect("/dashboard")

        flash("Invalid Credentials","danger")

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    return render_template("dashboard.html",name=session["user"])


@app.route("/logout")
def logout():

    session.pop("user",None)

    flash("Logged Out Successfully","success")

    return redirect("/login")


if __name__=="__main__":
    app.run(debug=True)