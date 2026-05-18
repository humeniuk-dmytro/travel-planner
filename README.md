# Travel Planner API

A REST API for managing travel projects and places to visit,
built with FastAPI and SQLite.

## Quick Start

### With Docker
```bash
docker compose up
```

### Without Docker
```bash
uv sync
uv run uvicorn app.main:app --reload
```

API available at: http://localhost:8000

Swagger docs: http://localhost:8000/docs

## Features

- Create travel projects with places in one request
- Places validated against Art Institute of Chicago API
- Maximum 10 places per project
- Mark places as visited
- Project auto-completes when all places are visited
- Cannot delete project with visited places

## Projects

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /projects/ | List all projects |
| POST | /projects/ | Create project (with optional places) |
| GET | /projects/{id} | Get project |
| PUT | /projects/{id} | Update project |
| DELETE | /projects/{id} | Delete project |

## Places

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /projects/{id}/places/ | List places |
| POST | /projects/{id}/places/ | Add place |
| GET | /projects/{id}/places/{pid} | Get place |
| PATCH | /projects/{id}/places/{pid} | Update notes/visited |

## Example Request

```bash
curl -X POST http://localhost:8000/projects/ \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "Art Trip",
    "places": [
      {"external_id": 27992},
      {"external_id": 111628}
    ]
  }'
```

## Tech Stack

- FastAPI
- SQLAlchemy + SQLite
- httpx
- Docker
