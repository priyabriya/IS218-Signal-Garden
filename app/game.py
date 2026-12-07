import json
import secrets

from flask import Blueprint, abort, flash, g, redirect, render_template, request, session, url_for

from .db import get_db
from .rules import LEVELS, PUZZLES, SYMBOLS, evaluate

bp = Blueprint("game", __name__)


def ensure_progress(user_id):
    get_db().execute("INSERT OR IGNORE INTO user_progress (user_id) VALUES (?)", (user_id,))
    return get_db().execute("SELECT * FROM user_progress WHERE user_id = ?", (user_id,)).fetchone()


@bp.get("/")
def index():
    progress = ensure_progress(g.user["id"]) if g.user else None
    return render_template("index.html", progress=progress)


@bp.route("/tutorial", methods=("GET", "POST"))
def tutorial():
    if g.user is None:
        return redirect(url_for("auth.login"))
    progress = ensure_progress(g.user["id"])
    if request.method == "POST":
        if request.form.get("action") == "continue":
            get_db().execute("UPDATE user_progress SET tutorial_complete = 1, updated_at = CURRENT_TIMESTAMP WHERE user_id = ?", (g.user["id"],))
            flash("Tutorial complete. Level 1 is ready.", "success")
            return redirect(url_for("game.levels"))

        guess = request.form.get("guess", "")
        if guess not in SYMBOLS:
            flash("Choose a symbol to check the practice sequence.", "error")
        else:
            practice = {
                "guess": guess,
                "is_correct": guess == "herb",
                "answer": "herb",
            }
            return render_template("game/tutorial.html", progress=progress, labels=SYMBOLS, practice=practice)
    return render_template("game/tutorial.html", progress=progress, labels=SYMBOLS, practice=None)


@bp.get("/levels")
def levels():
    if g.user is None:
        return redirect(url_for("auth.login"))
    progress = ensure_progress(g.user["id"])
    completed = get_db().execute(
        "SELECT turns.rule_name, MAX(results.is_correct) AS won FROM results JOIN turns ON turns.id = results.turn_id WHERE results.user_id = ? GROUP BY turns.rule_name",
        (g.user["id"],),
    ).fetchall()
    completed_names = {row["rule_name"] for row in completed if row["won"]}
    return render_template("game/levels.html", progress=progress, levels=LEVELS, completed=completed_names)


@bp.get("/levels/<int:level>")
def play_level(level):
    if g.user is None:
        return redirect(url_for("auth.login"))
    if level not in LEVELS:
        abort(404)
    progress = ensure_progress(g.user["id"])
    if not progress["tutorial_complete"] or level > progress["highest_level"] + 1:
        flash("Complete the tutorial and earlier levels to unlock this one.", "error")
        return redirect(url_for("game.levels"))
    puzzle = LEVELS[level]
    turn_id = secrets.token_urlsafe(18)
    get_db().execute(
        "INSERT INTO turns (id, user_id, rule_name, symbols, expected_symbol) VALUES (?, ?, ?, ?, ?)",
        (turn_id, g.user["id"], puzzle["name"], json.dumps(puzzle["symbols"]), puzzle["answer"]),
    )
    return render_template("game/level.html", turn_id=turn_id, level=level, puzzle=puzzle, labels=SYMBOLS)


@bp.post("/levels/<int:level>/<turn_id>")
def submit_level(level, turn_id):
    if g.user is None:
        return redirect(url_for("auth.login"))
    if level not in LEVELS:
        abort(404)
    connection = get_db()
    connection.execute("BEGIN IMMEDIATE")
    turn = connection.execute(
        "SELECT * FROM turns WHERE id = ? AND user_id = ? AND rule_name = ?",
        (turn_id, g.user["id"], LEVELS[level]["name"]),
    ).fetchone()
    if turn is None:
        connection.rollback()
        abort(404)
    guess = request.form.get("guess", "")
    if guess not in SYMBOLS:
        connection.rollback()
        flash("Choose a symbol before checking your prediction.", "error")
        return redirect(url_for("game.play_level", level=level))
    result = connection.execute("SELECT * FROM results WHERE turn_id = ? AND user_id = ?", (turn_id, g.user["id"])).fetchone()
    if result is None:
        correct = evaluate(guess, turn["expected_symbol"])
        connection.execute(
            "INSERT INTO results (turn_id, user_id, guess, expected_symbol, is_correct) VALUES (?, ?, ?, ?, ?)",
            (turn_id, g.user["id"], guess, turn["expected_symbol"], int(correct)),
        )
        result = connection.execute("SELECT * FROM results WHERE turn_id = ?", (turn_id,)).fetchone()
        if correct:
            connection.execute(
                "UPDATE user_progress SET highest_level = MAX(highest_level, ?), updated_at = CURRENT_TIMESTAMP WHERE user_id = ?",
                (level, g.user["id"]),
            )
    connection.commit()
    puzzle = LEVELS[level]
    progress = ensure_progress(g.user["id"])
    return render_template("game/level-result.html", result=result, labels=SYMBOLS, puzzle=puzzle, level=level, progress=progress)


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
    progress = ensure_progress(g.user["id"])
    cleared = connection.execute(
        "SELECT turns.rule_name FROM results JOIN turns ON turns.id = results.turn_id WHERE results.user_id = ? AND results.is_correct = 1",
        (g.user["id"],),
    ).fetchall()
    cleared_levels = {row["rule_name"] for row in cleared}
    results = connection.execute(
        """SELECT results.*, turns.rule_name, turns.symbols
           FROM results JOIN turns ON turns.id = results.turn_id
           WHERE results.user_id = ? ORDER BY results.created_at DESC, results.id DESC LIMIT 20""",
        (g.user["id"],),
    ).fetchall()
    return render_template("game/dashboard.html", summary=summary, results=results, labels=SYMBOLS, progress=progress, cleared_levels=cleared_levels)
