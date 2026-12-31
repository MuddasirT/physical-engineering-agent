from fastapi.testclient import TestClient
from physical_engineering_agent.serve import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_solve_is_explicitly_unimplemented():
    response = client.post("/solve", json={"task": "Calculate a sample load."})
    assert response.status_code == 200
    assert response.json()["status"] == "not_implemented"
