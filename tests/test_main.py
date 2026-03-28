import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_sheep():
    response = client.get("/sheep/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Spice"

def test_add_sheep():
    sheep_data = {
        "id": 2,
        "name": "Fluffy",
        "breed": "Suffolk",
        "sex": "Male"
    }

    response = client.post("/sheep", json=sheep_data)

    assert response.status_code == 200
    assert response.json()["name"] == "Fluffy"