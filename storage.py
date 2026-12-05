import json
from pathlib import Path

def save_json(data, file_path):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
    return path

def load_json(file_path):
    path = Path(file_path)
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)

def list_projects(projects_dir):
    directory = Path(projects_dir)
    if not directory.exists():
        return []
    return sorted(directory.glob("*/project.json"),
                  key=lambda p: p.stat().st_mtime, reverse=True)
