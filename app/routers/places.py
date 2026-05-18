from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Place, Project
from app.schemas import PlaceIn, PlaceOut, PlaceUpdate
from app.services.artic import get_artwork

router = APIRouter(prefix="/projects/{project_id}/places", tags=["places"])


@router.get("/", response_model=list[PlaceOut])
def list_places(project_id: int, db: Session = Depends(get_db)):
    p = db.get(Project, project_id)
    if not p:
        raise HTTPException(404, "Project not found")
    return p.places


@router.get("/{place_id}", response_model=PlaceOut)
def get_place(project_id: int, place_id: int, db: Session = Depends(get_db)):
    place = (
        db.query(Place)
        .filter(Place.id == place_id, Place.project_id == project_id)
        .first()
    )
    if not place:
        raise HTTPException(404, "Place not found")
    return place


@router.post("/", response_model=PlaceOut, status_code=201)
async def add_place(project_id: int, data: PlaceIn, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if not project:
        raise HTTPException(404, "Project not found")
    if len(project.places) >= 10:
        raise HTTPException(400, "Maximum 10 places per project")
    exists = (
        db.query(Place)
        .filter(Place.project_id == project_id, Place.external_id == data.external_id)
        .first()
    )
    if exists:
        raise HTTPException(400, "Place already in project")
    artwork = await get_artwork(data.external_id)
    if not artwork:
        raise HTTPException(400, "Artwork not found in Art Institute API")
    place = Place(
        external_id=data.external_id, title=artwork["title"], project_id=project_id
    )
    db.add(place)
    db.commit()
    db.refresh(place)
    return place


@router.patch("/{place_id}", response_model=PlaceOut)
def update_place(
    project_id: int, place_id: int, data: PlaceUpdate, db: Session = Depends(get_db)
):
    place = (
        db.query(Place)
        .filter(Place.id == place_id, Place.project_id == project_id)
        .first()
    )
    if not place:
        raise HTTPException(404, "Place not found")
    if data.notes is not None:
        place.notes = data.notes
    if data.visited is not None:
        place.visited = data.visited
        project = db.get(Project, project_id)
        if all(pl.visited for pl in project.places):
            project.completed = True
    db.commit()
    db.refresh(place)
    return place
