import pytest
from app import create_app


@pytest.fixture
def app(tmp_path):
    return create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret-key",
        "DATABASE": str(tmp_path / "test.sqlite"),
        "INSTANCE_PATH": str(tmp_path / "instance"),
        "SESSION_LIFETIME": __import__("datetime").timedelta(minutes=30),
    })


@pytest.fixture
def client(app):
    return app.test_client()


def csrf(client):
    response = client.get("/auth/register")
    return response.text.split('name="csrf_token" value="')[1].split('"')[0]


@pytest.fixture
def signup():
    return lambda client, username, password="garden-password-123", display="Garden Friend": client.post(
        "/auth/register",
        data={"csrf_token": csrf(client), "username": username, "password": password, "display_name": display},
        follow_redirects=True,
    )
