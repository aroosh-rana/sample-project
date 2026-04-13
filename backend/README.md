# Backend (FastAPI)

This folder contains a minimal FastAPI backend for the Newborn Care Tracker.

Quick start:

Install dependencies (from the project root):

```bash
python -m venv backend/.venv
backend/.venv\Scripts\activate
pip install -r backend/requirements.txt
```

Run the API (from the project root):

```bash
uvicorn backend.main:app --reload --port 8000
```

Endpoints:

- `GET /health` — health check
- `POST /visits` / `GET /visits` — create/list doctor visits
- `POST /prescriptions` / `GET /prescriptions` — create/list prescriptions (prescriptions are saved locally and a pseudo-`file://` URL is returned as the cloud location)
- `POST /reminders` / `GET /reminders` — create/list reminders

The storage implementation is intentionally simple (local JSON files). Replace `storage.save_prescription` with a real cloud upload (S3, GCS, etc.) when ready.
