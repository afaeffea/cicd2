import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client: # Создание тестового клиента
        yield client

def test_hello(client):
    rv = client.get('/')
    assert rv.status_code == 200
    assert b'Hello, CI/CD World!' in rv.data
    return "Hello, CI/CD World!"

@app.errorhandler(404)
def not_found(error):
    return "Endpoint not found", 404

@app.errorhandler(500)
def internal_error(error):
    return "Internal server error", 500