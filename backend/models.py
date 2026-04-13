from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class Visit(BaseModel):
    id: Optional[str]
    baby_name: str
    doctor: str
    notes: Optional[str] = None
    scheduled_at: datetime


class Prescription(BaseModel):
    id: Optional[str]
    baby_name: str
    medication: str
    dosage: Optional[str] = None
    issued_at: datetime
    cloud_url: Optional[str] = None


class Reminder(BaseModel):
    id: Optional[str]
    baby_name: str
    message: str
    remind_at: datetime
