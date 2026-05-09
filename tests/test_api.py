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
    assert create_response.json()["completed"] is False

    list_response = client.get("/todos")
    assert list_response.status_code == 200
    assert list_response.json() == [
        {"id": 1, "title": "Prepare interview notes", "completed": False}
    ]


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


def test_complete_todo():
    create_response = client.post("/todos", json={"title": "Finish task"})
    todo_id = create_response.json()["id"]

    complete_response = client.patch(f"/todos/{todo_id}/complete")
    assert complete_response.status_code == 200
    assert complete_response.json() == {
        "id": todo_id,
        "title": "Finish task",
        "completed": True,
    }


def test_complete_missing_todo():
    response = client.patch("/todos/999/complete")
    assert response.status_code == 404
    assert response.json()["detail"] == "Todo not found"


def test_list_todos_with_completed_filter():
    client.post("/todos", json={"title": "Open item"})
    closed_response = client.post("/todos", json={"title": "Closed item"})
    closed_id = closed_response.json()["id"]
    client.patch(f"/todos/{closed_id}/complete")

    completed_response = client.get("/todos?completed=true")
    assert completed_response.status_code == 200
    assert completed_response.json() == [
        {"id": closed_id, "title": "Closed item", "completed": True}
    ]

    open_response = client.get("/todos?completed=false")
    assert open_response.status_code == 200
    assert open_response.json() == [
        {"id": 1, "title": "Open item", "completed": False}
    ]
