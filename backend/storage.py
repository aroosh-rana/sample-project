import json
import os
import uuid
from typing import Dict, Any

BASE_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(BASE_DIR, exist_ok=True)


class Storage:
    def __init__(self):
        self.visits = {}
        self.prescriptions = {}
        self.reminders = {}

    def _write_json(self, path: str, data: Dict[str, Any]):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, default=str, indent=2)

    def save_visit(self, item: Dict[str, Any]):
        item_id = item.get("id") or str(uuid.uuid4())
        item["id"] = item_id
        self.visits[item_id] = item
        self._write_json(os.path.join(BASE_DIR, "visits.json"), self.visits)
        return item

    def list_visits(self):
        return list(self.visits.values())

    def save_prescription(self, item: Dict[str, Any]):
        item_id = item.get("id") or str(uuid.uuid4())
        item["id"] = item_id
        # Simulate cloud upload by writing to data/prescriptions/<id>.json
        pres_dir = os.path.join(BASE_DIR, "prescriptions")
        os.makedirs(pres_dir, exist_ok=True)
        path = os.path.join(pres_dir, f"{item_id}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(item, f, default=str, indent=2)
        # Provide a pseudo-URL as cloud location
        item["cloud_url"] = f"file://{path}"
        self.prescriptions[item_id] = item
        self._write_json(os.path.join(BASE_DIR, "prescriptions_index.json"), self.prescriptions)
        return item

    def list_prescriptions(self):
        return list(self.prescriptions.values())

    def save_reminder(self, item: Dict[str, Any]):
        item_id = item.get("id") or str(uuid.uuid4())
        item["id"] = item_id
        self.reminders[item_id] = item
        self._write_json(os.path.join(BASE_DIR, "reminders.json"), self.reminders)
        return item

    def list_reminders(self):
        return list(self.reminders.values())


storage = Storage()
