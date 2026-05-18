from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Place, Project
from app.schemas import ProjectCreate, ProjectOut, ProjectUpdate
from app.services.artic import get_artwork

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("/", response_model=list[ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()


@router.get("/{id}", response_model=ProjectOut)
def get_project(id: int, db: Session = Depends(get_db)):
    p = db.get(Project, id)
    if not p:
        raise HTTPException(404, "Project not found")
    return p


@router.post("/", response_model=ProjectOut, status_code=201)
async def create_project(data: ProjectCreate, db: Session = Depends(get_db)):
    if len(data.places) > 10:
        raise HTTPException(400, "Maximum 10 places per project")
    project = Project(
        name=data.name, description=data.description, start_date=data.start_date
    )
    db.add(project)
    db.flush()
    for place_in in data.places:
        artwork = await get_artwork(place_in.external_id)
        if not artwork:
            raise HTTPException(400, f"Artwork {place_in.external_id} not found")
        db.add(
            Place(
                external_id=place_in.external_id,
                title=artwork["title"],
                project_id=project.id,
            )
        )
    db.commit()
    db.refresh(project)
    return project


@router.put("/{id}", response_model=ProjectOut)
def update_project(id: int, data: ProjectUpdate, db: Session = Depends(get_db)):
    p = db.get(Project, id)
    if not p:
        raise HTTPException(404, "Project not found")
    if data.name:
        p.name = data.name
    if data.description is not None:
        p.description = data.description
    if data.start_date is not None:
        p.start_date = data.start_date
    db.commit()
    db.refresh(p)
    return p


@router.delete("/{id}", status_code=204)
def delete_project(id: int, db: Session = Depends(get_db)):
    p = db.get(Project, id)
    if not p:
        raise HTTPException(404, "Project not found")
    if any(pl.visited for pl in p.places):
        raise HTTPException(400, "Cannot delete project with visited places")
    db.delete(p)
    db.commit()
