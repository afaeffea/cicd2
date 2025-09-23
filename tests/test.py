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
    