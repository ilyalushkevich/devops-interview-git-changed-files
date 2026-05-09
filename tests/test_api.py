from fastapi.testclient import TestClient

from src.api import routes
from src.main import app

client = TestClient(app)


def setup_function():
    routes.todo_service._todos = []
    routes.todo_service._next_id = 1


def test_healthcheck():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_todo():
    create_response = client.post("/todos", json={"title": "Prepare interview notes"})
    assert create_response.status_code == 201
    assert create_response.json()["id"] == 1

    list_response = client.get("/todos")
    assert list_response.status_code == 200
    assert list_response.json() == [{"id": 1, "title": "Prepare interview notes"}]


def test_delete_todo():
    create_response = client.post("/todos", json={"title": "Temporary task"})
    todo_id = create_response.json()["id"]

    delete_response = client.delete(f"/todos/{todo_id}")
    assert delete_response.status_code == 204

    list_response = client.get("/todos")
    assert list_response.json() == []


def test_delete_missing_todo():
    response = client.delete("/todos/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Todo not found"
