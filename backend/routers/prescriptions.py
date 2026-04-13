from fastapi import APIRouter
from typing import List
from backend.models import Prescription
from backend.storage import storage

router = APIRouter()


@router.post("/", response_model=Prescription)
def create_prescription(p: Prescription):
    return storage.save_prescription(p.dict())


@router.get("/", response_model=List[Prescription])
def list_prescriptions():
    return storage.list_prescriptions()
