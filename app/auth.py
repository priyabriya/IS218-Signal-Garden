import hashlib
import re
import secrets
from datetime import datetime, timedelta, timezone

from flask import Blueprint, current_app, flash, g, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from .db import get_db

bp = Blueprint("auth", __name__, url_prefix="/auth")


def token_hash(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def issue_session(user_id):
    token = secrets.token_urlsafe(32)
    expires = datetime.now(timezone.utc) + current_app.config["SESSION_LIFETIME"]
    get_db().execute(
        "INSERT INTO sessions (user_id, token_hash, expires_at) VALUES (?, ?, ?)",
        (user_id, token_hash(token), expires.isoformat()),
    )
    session.clear()
    session.permanent = True
    session["session_id"] = token


@bp.route("/register", methods=("GET", "POST"))
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        display_name = request.form.get("display_name", "").strip()
        password = request.form.get("password", "")
        error = None
        if not re.fullmatch(r"[a-zA-Z0-9_]{3,30}", username):
            error = "Username must be 3–30 letters, numbers, or underscores."
        elif not 1 <= len(display_name) <= 40:
            error = "Display name must be 1–40 characters."
        elif not 12 <= len(password) <= 128:
            error = "Password must be 12–128 characters."
        if error is None:
            connection = get_db()
            try:
                cursor = connection.execute(
                    "INSERT INTO users (username, display_name, password_hash) VALUES (?, ?, ?)",
                    (username, display_name, generate_password_hash(password)),
                )
                issue_session(cursor.lastrowid)
            except Exception as exception:
                if "UNIQUE constraint failed" in str(exception):
                    error = "That username is already in use. Choose another one."
                else:
                    raise
            if error is None:
                return redirect(url_for("game.new_turn"))
        flash(error, "error")
    return render_template("auth/register.html")


@bp.route("/login", methods=("GET", "POST"))
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        user = get_db().execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if user is None or not check_password_hash(user["password_hash"], password):
            flash("Username or password is incorrect.", "error")
        else:
            issue_session(user["id"])
            return redirect(url_for("game.dashboard"))
    return render_template("auth/login.html")


@bp.post("/logout")
def logout():
    session_id = session.get("session_id")
    if session_id:
        get_db().execute(
            "UPDATE sessions SET revoked_at = CURRENT_TIMESTAMP WHERE token_hash = ? AND revoked_at IS NULL",
            (token_hash(session_id),),
        )
    session.clear()
    flash("You have signed out.", "success")
    return redirect(url_for("game.index"))


@bp.route("/account", methods=("GET", "POST"))
def account():
    if g.user is None:
        return redirect(url_for("auth.login"))
    if request.method == "POST":
        display_name = request.form.get("display_name", "").strip()
        if not 1 <= len(display_name) <= 40:
            flash("Display name must be 1–40 characters.", "error")
        else:
            get_db().execute("UPDATE users SET display_name = ? WHERE id = ?", (display_name, g.user["id"]))
            flash("Display name updated.", "success")
            return redirect(url_for("auth.account"))
    return render_template("auth/account.html")


@bp.route("/password", methods=("GET", "POST"))
def password():
    if g.user is None:
        return redirect(url_for("auth.login"))
    if request.method == "POST":
        current = request.form.get("current_password", "")
        new = request.form.get("new_password", "")
        confirm = request.form.get("confirm_password", "")
        user = get_db().execute("SELECT password_hash FROM users WHERE id = ?", (g.user["id"],)).fetchone()
        if not check_password_hash(user["password_hash"], current):
            flash("Current password is incorrect.", "error")
        elif not 12 <= len(new) <= 128:
            flash("New password must be 12–128 characters.", "error")
        elif new != confirm:
            flash("New passwords do not match.", "error")
        else:
            connection = get_db()
            connection.execute("BEGIN IMMEDIATE")
            try:
                connection.execute("UPDATE users SET password_hash = ? WHERE id = ?", (generate_password_hash(new), g.user["id"]))
                connection.execute("UPDATE sessions SET revoked_at = CURRENT_TIMESTAMP WHERE user_id = ? AND revoked_at IS NULL", (g.user["id"],))
                connection.commit()
            except Exception:
                connection.rollback()
                raise
            session.clear()
            flash("Password changed. Please sign in again.", "success")
            return redirect(url_for("auth.login"))
    return render_template("auth/password.html")
