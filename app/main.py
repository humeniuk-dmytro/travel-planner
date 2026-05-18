from fastapi import FastAPI

from app.database import Base, engine
from app.routers import places, projects

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Travel Planner")
app.include_router(projects.router)
app.include_router(places.router)
