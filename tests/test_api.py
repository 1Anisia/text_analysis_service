import pytest
from fastapi.testclient import TestClient
from src.text_analysis.storage import init_db
from src.text_analysis.app import app


@pytest.fixture(autouse=True)
def setup_db():
    init_db()


client = TestClient(app)


def test_analyze_returns_task_id():
    response = client.post("/analyze", json={"text": "Hello world this is a test"})
    assert response.status_code == 200
    data = response.json()
    assert "task_id" in data
    assert data["status"] == "pending"


def test_analyze_empty_text_fails():
    response = client.post("/analyze", json={"text": ""})
    assert response.status_code == 422


def test_analyze_too_long_text_fails():
    response = client.post("/analyze", json={"text": "a" * 10001})
    assert response.status_code == 422


def test_get_task_returns_task():
    create = client.post("/analyze", json={"text": "Hello world this is a test"})
    task_id = create.json()["task_id"]

    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id


def test_get_task_not_found():
    response = client.get("/tasks/nonexistent-id")
    assert response.status_code == 404


def test_get_all_tasks_returns_list():
    client.post("/analyze", json={"text": "Hello world this is a test"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)