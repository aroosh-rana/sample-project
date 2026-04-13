from fastapi import APIRouter
from typing import List
from backend.models import Visit
from backend.storage import storage

router = APIRouter()


@router.post("/", response_model=Visit)
def create_visit(v: Visit):
    return storage.save_visit(v.dict())


@router.get("/", response_model=List[Visit])
def list_visits():
    return storage.list_visits()
