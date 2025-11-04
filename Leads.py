from pathlib import Path
import json, csv

class Leads:
    def __init__(self):
        self.leads = csv
        self.DATA_DIR = Path(__file__).resolve().parent / "data"
        self.DATA_DIR.mkdir(exist_ok=True)
        self.DB_PATH = self.DATA_DIR / "leads.json"

    def read_leads(self):
        return self._load()

    def _save(self):
        self.DB_PATH.write_text(json.dumps(self.leads, ensure_ascii=False, indent=2), encoding="utf-8")

    def _load(self):
        if not self.DB_PATH.exists():
            return []
        try:
            return json.loads(self.DB_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []

    def create_lead(self):
        leads = self._load()
        leads.append(self)
        self._save()

    def export_csv(self, path=None):
        path = Path(path) if path else (self.DATA_DIR / "leads.csv")
        leads = self._load()
        try:
            with path.open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=["name", "company", "email", "stage", "created"])
                w.writeheader()
                for row in leads:
                    w.writerow(row)
            return path
        except PermissionError:
            return None