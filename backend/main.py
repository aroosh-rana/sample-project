from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routers import visits, prescriptions, reminders

app = FastAPI(title="Newborn Care Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(visits.router, prefix="/visits", tags=["visits"])
app.include_router(prescriptions.router, prefix="/prescriptions", tags=["prescriptions"])
app.include_router(reminders.router, prefix="/reminders", tags=["reminders"])


@app.get("/health")
def health():
    return {"status": "ok"}
