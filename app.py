from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import wraps
from werkzeug.security import check_password_hash
from flask_wtf.csrf import CSRFProtect
import subprocess
import os
import re

app = Flask(__name__)

# Security configuration
app.secret_key = os.environ.get("SECRET_KEY", "temporary-key-change-before-deployment")
csrf = CSRFProtect(app)

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)

# Admin credentials
ADMIN_USERNAME = "admin"

ADMIN_PASSWORD_HASH = "scrypt:32768:8:1$SuaACJZBG7QS69dL$b5b7a8172800f402daa095ab92d39297b8902611d00b73a2cd30002789593c39b5a55bc5a677da3b0b1fb794b79aff7cd2a84bb11b9528c36853fce85061ef8b"

PRINTER = "PDF"
ADMIN_LINUX_USER = "tashfin"
HELPER = "/usr/local/sbin/print-access-helper"


# Login protection
def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return func(*args, **kwargs)
    return wrapper


# Get normal Linux users
def get_linux_users():

    result = subprocess.run(
        ["getent", "passwd"],
        capture_output=True,
        text=True,
        check=True
    )

    users = []

    for line in result.stdout.splitlines():

        fields = line.split(":")

        if len(fields) != 7:
            continue

        username = fields[0]
        uid = int(fields[2])
        shell = fields[6]

        if (
            uid >= 1000
            and username != "nobody"
            and shell not in ["/usr/sbin/nologin", "/bin/false"]
        ):
            users.append(username)

    return users


# Get current CUPS permissions
def get_allowed_users():

    result = subprocess.run(
        ["lpstat", "-l", "-p", PRINTER],
        capture_output=True,
        text=True,
        check=True
    )

    allowed = set()
    reading_users = False

    for line in result.stdout.splitlines():

        if "Users allowed:" in line:
            reading_users = True
            continue

        if "Forms allowed:" in line:
            break

        if reading_users and line.strip():
            allowed.add(line.strip())

    return allowed


# Login
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if (
            username == ADMIN_USERNAME
            and check_password_hash(ADMIN_PASSWORD_HASH, password)
        ):
            session.clear()
            session["logged_in"] = True
            return redirect(url_for("dashboard"))

        flash("Invalid username or password!")

    return render_template("login.html")


# Dashboard
@app.route("/dashboard")
@login_required
def dashboard():

    try:
        users = get_linux_users()
        allowed_users = get_allowed_users()

        user_data = []

        for username in users:

            user_data.append({
                "username": username,
                "allowed": username in allowed_users,
                "is_admin": username == ADMIN_LINUX_USER
            })

        return render_template(
            "dashboard.html",
            users=user_data
        )

    except subprocess.CalledProcessError:
        flash("Unable to retrieve printer information.")
        return render_template("dashboard.html", users=[])


# Allow / Block user
@app.route("/update-access", methods=["POST"])
@login_required
def update_access():

    username = request.form.get("username", "")
    action = request.form.get("action", "")

    if not re.fullmatch(r"[a-z_][a-z0-9_-]*[$]?", username):
        flash("Invalid username.")
        return redirect(url_for("dashboard"))

    if username == ADMIN_LINUX_USER and action == "block":
        flash("Admin account cannot be blocked.")
        return redirect(url_for("dashboard"))

    if username not in get_linux_users():
        flash("User does not exist or is not eligible.")
        return redirect(url_for("dashboard"))

    if action not in ["allow", "block"]:
        flash("Invalid action.")
        return redirect(url_for("dashboard"))

    try:

        result = subprocess.run(
            ["sudo", HELPER, action, username],
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode == 0:
            flash(f"{username}: Permission {action}ed successfully.")
        else:
            flash(result.stderr or result.stdout or "Permission update failed.")

    except subprocess.TimeoutExpired:
        flash("Permission update timed out.")

    except Exception:
        flash("An unexpected error occurred.")

    return redirect(url_for("dashboard"))


# Logout
@app.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
