import re
from datetime import datetime, timedelta, timezone

from app.db import get_db


def test_registration_login_and_private_history(client, signup):
    signup(client, "playerone")
    assert b"Your history is empty" in client.get("/dashboard").data
    client.post("/auth/logout", data={"csrf_token": _csrf(client)})
    bad = client.post("/auth/login", data={"csrf_token": _csrf(client), "username": "playerone", "password": "wrong-password"})
    assert b"Username or password is incorrect" in bad.data


def test_another_user_cannot_submit_turn(client, signup):
    signup(client, "playerone")
    play = client.get("/play")
    turn_id = re.search(r"/play/([^\"]+)", play.text).group(1)
    client.post("/auth/logout", data={"csrf_token": _csrf(client)})
    signup(client, "playertwo")
    response = client.post(f"/play/{turn_id}", data={"csrf_token": _csrf(client), "guess": "seedling"})
    assert response.status_code == 404


def test_expired_server_session_is_rejected(client, signup, app):
    signup(client, "playerone")
    with app.app_context():
        db = get_db()
        db.execute("UPDATE sessions SET expires_at = ?", ((datetime.now(timezone.utc) - timedelta(minutes=1)).isoformat(),))
    response = client.get("/dashboard", follow_redirects=True)
    assert b"Sign in" in response.data


def test_duplicate_submit_saves_one_result(client, signup, app):
    signup(client, "playerone")
    play = client.get("/play")
    turn_id = re.search(r"/play/([^\"]+)", play.text).group(1)
    token = _csrf(client)
    first = client.post(f"/play/{turn_id}", data={"csrf_token": token, "guess": "seedling"})
    second = client.post(f"/play/{turn_id}", data={"csrf_token": token, "guess": "flower"})
    assert b"Pattern complete" in first.data and b"Pattern complete" in second.data
    with app.app_context():
        saved = get_db().execute("SELECT COUNT(*), MIN(guess) FROM results WHERE turn_id = ?", (turn_id,)).fetchone()
    assert saved[0] == 1
    assert saved[1] == "seedling"


def test_password_change_revokes_sessions(client, signup):
    signup(client, "playerone")
    client.post("/auth/password", data={"csrf_token": _csrf(client), "current_password": "garden-password-123", "new_password": "another-garden-pass-456", "confirm_password": "another-garden-pass-456"})
    assert b"Password changed" in client.get("/dashboard", follow_redirects=True).data
    bad = client.post("/auth/login", data={"csrf_token": _csrf(client), "username": "playerone", "password": "garden-password-123"})
    assert b"Username or password is incorrect" in bad.data


def test_tutorial_unlocks_levels_and_progress_survives_signout(client, signup):
    signup(client, "levelplayer")
    blocked = client.get("/levels/2", follow_redirects=True)
    assert b"Choose a signal" in blocked.data
    client.post("/tutorial", data={"csrf_token": _csrf(client)})
    level_one = client.get("/levels/1")
    assert b"First Light" in level_one.data
    turn_id = re.search(r"/levels/1/([^\"]+)", level_one.text).group(1)
    client.post(f"/levels/1/{turn_id}", data={"csrf_token": _csrf(client), "guess": "seedling"})
    levels = client.get("/levels")
    assert b"Three Beat Bloom" in levels.data
    client.post("/auth/logout", data={"csrf_token": _csrf(client)})
    client.post("/auth/login", data={"csrf_token": _csrf(client), "username": "levelplayer", "password": "garden-password-123"})
    dashboard = client.get("/dashboard")
    assert b"1/3" in dashboard.data
    assert b"Level 1" in dashboard.data


def _csrf(client):
    response = client.get("/auth/login")
    return response.text.split('name="csrf_token" value="')[1].split('"')[0]
