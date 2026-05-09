# Minimal FastAPI TODO API project for DevOps interview practice.

## What is included

- FastAPI application with simple in-memory TODO storage.
- Endpoints:
  - `GET /todos`
  - `POST /todos`
  - `DELETE /todos/{todo_id}`
  - `GET /health`
- Request logging middleware.
- Basic tests for API behavior.
- Flake8 linting with a minimal config (`.flake8`).

## Project structure

```text
src/
  app/
    main.py
    api/routes.py
    core/config.py
    core/logger.py
    services/todo_service.py
    models/todo.py
tests/test_api.py
requirements.txt
README.md
```

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the API:

```bash
uvicorn src.app.main:app --reload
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

Health check:

```bash
curl http://127.0.0.1:8000/health
```

## Lint

```bash
flake8 .
```
