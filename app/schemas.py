from pydantic import BaseModel


class PlaceIn(BaseModel):
    external_id: int


class PlaceUpdate(BaseModel):
    notes: str | None = None
    visited: bool | None = None


class PlaceOut(BaseModel):
    id: int
    external_id: int
    title: str
    notes: str | None
    visited: bool
    model_config = {"from_attributes": True}


class ProjectCreate(BaseModel):
    name: str
    description: str | None = None
    start_date: str | None = None
    places: list[PlaceIn] = []


class ProjectUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    start_date: str | None = None


class ProjectOut(BaseModel):
    id: int
    name: str
    description: str | None
    start_date: str | None
    completed: bool
    places: list[PlaceOut] = []
    model_config = {"from_attributes": True}
