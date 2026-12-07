import json
import secrets

from flask import Blueprint, abort, flash, g, redirect, render_template, request, session, url_for

from .db import get_db
from .rules import PUZZLES, SYMBOLS, evaluate

bp = Blueprint("game", __name__)


@bp.get("/")
def index():
    return render_template("index.html")


@bp.get("/play")
def new_turn():
    if g.user is None:
        return redirect(url_for("auth.login"))
    puzzle = secrets.choice(PUZZLES)
    turn_id = secrets.token_urlsafe(18)
    get_db().execute(
        "INSERT INTO turns (id, user_id, rule_name, symbols, expected_symbol) VALUES (?, ?, ?, ?, ?)",
        (turn_id, g.user["id"], puzzle["name"], json.dumps(puzzle["symbols"]), puzzle["answer"]),
    )
    return render_template("game/play.html", turn_id=turn_id, puzzle=puzzle, labels=SYMBOLS)


@bp.post("/play/<turn_id>")
def submit(turn_id):
    if g.user is None:
        return redirect(url_for("auth.login"))
    connection = get_db()
    connection.execute("BEGIN IMMEDIATE")
    turn = connection.execute("SELECT * FROM turns WHERE id = ? AND user_id = ?", (turn_id, g.user["id"])).fetchone()
    if turn is None:
        connection.rollback()
        abort(404)
    guess = request.form.get("guess", "")
    if guess not in SYMBOLS:
        connection.rollback()
        flash("Choose one of the symbol buttons before submitting.", "error")
        return redirect(url_for("game.new_turn"))
    existing = connection.execute("SELECT * FROM results WHERE turn_id = ? AND user_id = ?", (turn_id, g.user["id"])).fetchone()
    if existing is None:
        correct = evaluate(guess, turn["expected_symbol"])
        connection.execute(
            "INSERT INTO results (turn_id, user_id, guess, expected_symbol, is_correct) VALUES (?, ?, ?, ?, ?)",
            (turn_id, g.user["id"], guess, turn["expected_symbol"], int(correct)),
        )
        existing = connection.execute("SELECT * FROM results WHERE turn_id = ?", (turn_id,)).fetchone()
    connection.commit()
    symbols = json.loads(turn["symbols"])
    puzzle = {"symbols": symbols, "name": turn["rule_name"]}
    return render_template("game/result.html", result=existing, labels=SYMBOLS, puzzle=puzzle)


@bp.get("/dashboard")
def dashboard():
    if g.user is None:
        return redirect(url_for("auth.login"))
    connection = get_db()
    summary = connection.execute(
        "SELECT COUNT(*) AS total, COALESCE(SUM(is_correct), 0) AS correct FROM results WHERE user_id = ?",
        (g.user["id"],),
    ).fetchone()
    results = connection.execute(
        """SELECT results.*, turns.rule_name, turns.symbols
           FROM results JOIN turns ON turns.id = results.turn_id
           WHERE results.user_id = ? ORDER BY results.created_at DESC, results.id DESC LIMIT 20""",
        (g.user["id"],),
    ).fetchall()
    return render_template("game/dashboard.html", summary=summary, results=results, labels=SYMBOLS)
