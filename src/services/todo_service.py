from typing import List

from src.models.todo import Todo, TodoCreate


class TodoService:
    def __init__(self) -> None:
        self._todos: List[Todo] = []
        self._next_id = 1

    def list_todos(self) -> List[Todo]:
        return self._todos

    def create_todo(self, payload: TodoCreate) -> Todo:
        todo = Todo(id=self._next_id, title=payload.title)
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def delete_todo(self, todo_id: int) -> bool:
        for index, todo in enumerate(self._todos):
            if todo.id == todo_id:
                del self._todos[index]
                return True
        return False
