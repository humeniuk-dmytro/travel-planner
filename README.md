# Travel Planner API

## Quick start
docker compose up
# or
uv run uvicorn app.main:app --reload

## Docs
http://localhost:8000/docs

## API
POST   /projects              create project (with places)
GET    /projects              list all
GET    /projects/{id}         get one
PUT    /projects/{id}         update
DELETE /projects/{id}         delete (if no visited places)

POST   /projects/{id}/places  add place
GET    /projects/{id}/places  list places
GET    /projects/{id}/places/{pid}  get one
PATCH  /projects/{id}/places/{pid}  update notes/visited