from typing import List

from fastapi import APIRouter, HTTPException, status

from src.models.todo import Todo, TodoCreate
from src.services.todo_service import TodoService

router = APIRouter()
todo_service = TodoService()


@router.get("/todos", response_model=List[Todo])
def list_todos() -> List[Todo]:
    return todo_service.list_todos()


@router.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(payload: TodoCreate) -> Todo:
    return todo_service.create_todo(payload)


@router.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int) -> None:
    deleted = todo_service.delete_todo(todo_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")


@router.get("/health")
def healthcheck() -> dict:
    return {"status": "ok"}
