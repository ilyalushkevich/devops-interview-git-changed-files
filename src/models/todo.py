from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)


class Todo(BaseModel):
    id: int
    title: str
    completed: bool = False
