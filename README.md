# Minimal FastAPI TODO API project

## What is included

- FastAPI application with simple in-memory TODO storage.
- Endpoints:
  - `GET /todos`
  - `GET /todos?completed=true|false`
  - `POST /todos`
  - `DELETE /todos/{todo_id}`
  - `PATCH /todos/{todo_id}/complete`
  - `GET /health`
- Request logging middleware.
- Basic tests for API behavior.
- Flake8 linting with a minimal config (`.flake8`).

## Project structure

```text
.
├── src/
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   ├── config.py
│   │   └── logger.py
│   ├── main.py
│   ├── models/
│   │   └── todo.py
│   └── services/
│       └── todo_service.py
├── tests/
│   └── test_api.py
├── requirements.txt
└── README.md
```

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the API:

```bash
uvicorn src.main:app --reload
```

## Example requests

Create TODO:

```bash
curl -X POST http://127.0.0.1:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Practice git diff questions"}'
```

List TODOs:

```bash
curl http://127.0.0.1:8000/todos
```

Complete TODO:

```bash
curl -X PATCH http://127.0.0.1:8000/todos/1/complete
```

List only completed TODOs:

```bash
curl "http://127.0.0.1:8000/todos?completed=true"
```

Health check:

```bash
curl http://127.0.0.1:8000/health
```

## Lint

```bash
flake8 .
```
