from flask import Flask, render_template, request, redirect
from flask import url_for, flash, session

import bcrypt

from config import SECRET_KEY, DEBUG
from database import connection, cursor

app = Flask(__name__)

app.secret_key = SECRET_KEY

# ==========================
# Home
# ==========================

@app.route("/")
def index():

    return render_template("index.html")

# ==========================
# Register
# ==========================

@app.route("/register", methods=["GET", "POST"])

def register():

    if request.method == "POST":

        username = request.form["username"].strip()

        email = request.form["email"].strip()

        password = request.form["password"]

        confirm_password = request.form["confirm_password"]

        # ----------------------
        # Empty Validation
        # ----------------------

        if username == "" or email == "" or password == "":

            flash("All fields are required.")

            return redirect(url_for("register"))

        # ----------------------
        # Duplicate User Check
        # ----------------------

        cursor.execute(

            "SELECT * FROM users WHERE username=%s OR email=%s",

            (username, email)

        )

        user = cursor.fetchone()

        if user:

            flash("Username or Email already exists!")

            return redirect(url_for("register"))

        # ----------------------
        # Password Length
        # ----------------------

        if len(password) < 8:

            flash("Password must be at least 8 characters.")

            return redirect(url_for("register"))

        if len(password) > 12:

            flash("Password should not exceed 12 characters.")

            return redirect(url_for("register"))

        # ----------------------
        # Password Match
        # ----------------------

        if password != confirm_password:

            flash("Passwords do not match!")

            return redirect(url_for("register"))

        # ----------------------
        # Hash Password
        # ----------------------

        hashed_password = bcrypt.hashpw(

            password.encode(),

            bcrypt.gensalt()

        )

        # ----------------------
        # Insert User
        # ----------------------

        cursor.execute(

            """
            INSERT INTO users
            (username,email,password)

            VALUES
            (%s,%s,%s)
            """,

            (

                username,

                email,

                hashed_password.decode()

            )

        )

        connection.commit()

        flash("Registration Successful!")

        return redirect(url_for("login"))

    return render_template("register.html")

# ==========================
# Login
# ==========================

@app.route("/login", methods=["GET", "POST"])

def login():

    if request.method == "POST":

        username = request.form["username"].strip()

        password = request.form["password"]

        # Check if username exists
        cursor.execute(

            "SELECT * FROM users WHERE username=%s",

            (username,)

        )

        user = cursor.fetchone()

        if user:

            stored_password = user[3]

            # Verify bcrypt password
            if bcrypt.checkpw(

                password.encode(),

                stored_password.encode()

            ):

                # Create Session
                session["user_id"] = user[0]
                session["username"] = user[1]
                session["email"] = user[2]

                flash("Login Successful!")

                return redirect(url_for("dashboard"))

            else:

                flash("Incorrect Password!")

                return redirect(url_for("login"))

        else:

            flash("Username does not exist!")

            return redirect(url_for("login"))

    return render_template("login.html")


# ==========================
# Dashboard
# ==========================

@app.route("/dashboard")

def dashboard():

    if "user_id" not in session:

        flash("Please login first.")

        return redirect(url_for("login"))

    return render_template("dashboard.html")


# ==========================
# Logout
# ==========================

@app.route("/logout")

def logout():

    session.clear()

    flash("Logged out successfully.")

    return redirect(url_for("login"))


# ==========================
# Run Application
# ==========================

if __name__ == "__main__":

    app.run(
        debug=DEBUG
    )