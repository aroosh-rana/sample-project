# Frontend (React + Vite)

Simple React frontend displaying visits, prescriptions, and reminders in tables.

Quick start (from project root):

```bash
cd frontend
npm install
npm run dev
```

The frontend fetches API data from `/visits`, `/prescriptions`, and `/reminders`. When running backend locally on port 8000, you may need to proxy or run a dev server with CORS enabled (the backend allows `*` origins in the example).
