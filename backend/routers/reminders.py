from fastapi import APIRouter
from typing import List
from backend.models import Reminder
from backend.storage import storage

router = APIRouter()


@router.post("/", response_model=Reminder)
def create_reminder(r: Reminder):
    return storage.save_reminder(r.dict())


@router.get("/", response_model=List[Reminder])
def list_reminders():
    return storage.list_reminders()
