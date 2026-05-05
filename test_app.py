import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_home_status_code(client):
    response = client.get("/")
    assert response.status_code == 200

def test_home_message(client):
    response = client.get("/")
    data = response.get_json()
    assert data["message"] == "Welcome to my CI/CD Flask App!"
    assert data["status"] == "running"

def test_health_status_code(client):
    response = client.get("/health")
    assert response.status_code == 200

def test_health_response(client):
    response = client.get("/health")
    data = response.get_json()
    assert data["status"] == "healthy"

def test_add_two_numbers(client):
    response = client.get("/add/3/5")
    data = response.get_json()
    assert data["result"] == 8

def test_add_zero(client):
    response = client.get("/add/0/0")
    data = response.get_json()
    assert data["result"] == 0

def test_add_large_numbers(client):
    response = client.get("/add/1000/2000")
    data = response.get_json()
    assert data["result"] == 3000

def test_greet_user(client):
    response = client.get("/greet/Sonam")
    data = response.get_json()
    assert data["greeting"] == "Hello, Sonam!"

def test_greet_status_code(client):
    response = client.get("/greet/Tashi")
    assert response.status_code == 200

def test_simple_math():
    assert 1 + 1 == 2

def test_string_concat():
    assert "Hello, " + "World!" == "Hello, World!"