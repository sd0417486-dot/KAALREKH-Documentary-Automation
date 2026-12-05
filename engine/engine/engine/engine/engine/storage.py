import json
from pathlib import Path


def save_json(data, file_path):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

    return path


def load_json(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def list_projects(projects_dir):
    directory = Path(projects_dir)

    if not directory.exists():
        return []

    return sorted(
        directory.glob("*/project.json"),
        key=lambda path: path.stat().st_mtime,
        reverse=True
    )
