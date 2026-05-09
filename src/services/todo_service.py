from typing import List, Optional

from src.models.todo import Todo, TodoCreate


class TodoService:
    def __init__(self) -> None:
        self._todos: List[Todo] = []
        self._next_id = 1

    def list_todos(self, completed: Optional[bool] = None) -> List[Todo]:
        if completed is None:
            return self._todos
        return [todo for todo in self._todos if todo.completed is completed]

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

    def complete_todo(self, todo_id: int) -> Optional[Todo]:
        for index, todo in enumerate(self._todos):
            if todo.id == todo_id:
                updated_todo = Todo(id=todo.id, title=todo.title, completed=True)
                self._todos[index] = updated_todo
                return updated_todo
        return None
