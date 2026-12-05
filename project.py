from datetime import datetime, timezone
from pathlib import Path
import re
from .config import PROJECTS_DIR
from .storage import save_json

def create_project(topic, language="Hindi", duration="12–15 Minutes"):
    if not topic or not topic.strip():
        raise ValueError("Documentary topic is required.")
    now = datetime.now(timezone.utc)
    safe = re.sub(r"[^\w-]+", "_", topic.strip(), flags=re.UNICODE)[:60].strip("_") or "documentary"
    project_id = now.strftime("%Y%m%d_%H%M%S")
    folder = PROJECTS_DIR / f"{project_id}_{safe}"
    folder.mkdir(parents=True, exist_ok=True)
    project = {
        "project_id": project_id,
        "topic": topic.strip(),
        "language": language,
        "duration": duration,
        "status": "brief_created",
        "created_at": now.isoformat()
    }
    save_json(project, folder / "project.json")
    return project
