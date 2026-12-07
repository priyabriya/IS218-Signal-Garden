import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

from flask import Flask, abort, g, redirect, render_template, request, session, url_for
from flask_wtf.csrf import CSRFProtect

from . import auth, db, game

csrf = CSRFProtect()


def create_app(test_config=None):
    test_config = test_config or {}
    app = Flask(
        __name__,
        instance_relative_config=True,
        instance_path=test_config.get("INSTANCE_PATH"),
    )
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SIGNAL_GARDEN_SECRET", "local-development-key-change-me"),
        DATABASE=os.environ.get("SIGNAL_GARDEN_DATABASE", str(Path(app.instance_path) / "signal-garden.sqlite")),
        SESSION_LIFETIME=timedelta(hours=8),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("SIGNAL_GARDEN_HTTPS", "0") == "1",
    )
    app.config.update(test_config)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    db.init_app(app)
    csrf.init_app(app)

    app.register_blueprint(auth.bp)
    app.register_blueprint(game.bp)

    @app.before_request
    def load_signed_in_user():
        g.user = None
        session_id = session.get("session_id")
        if not session_id:
            return
        now = datetime.now(timezone.utc).isoformat()
        user = db.get_db().execute(
            """SELECT users.id, users.username, users.display_name
               FROM sessions JOIN users ON users.id = sessions.user_id
               WHERE sessions.token_hash = ? AND sessions.revoked_at IS NULL
                 AND sessions.expires_at > ?""",
            (auth.token_hash(session_id), now),
        ).fetchone()
        if user is None:
            session.clear()
            return
        g.user = user

    @app.context_processor
    def current_user():
        return {"current_user": g.get("user")}

    @app.errorhandler(400)
    def bad_request(error):
        if request.path.startswith("/auth/") or request.path.startswith("/account"):
            return render_template("error.html", message="The form expired or could not be verified. Reload the page and try again."), 400
        return render_template("error.html", message="That request could not be completed. Please try again."), 400

    @app.errorhandler(404)
    def not_found(error):
        return render_template("error.html", message="We couldn't find that page."), 404

    @app.errorhandler(403)
    def forbidden(error):
        return render_template("error.html", message="You don't have access to that item."), 403

    return app
