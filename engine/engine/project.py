from datetime import datetime
from pathlib import Path
import json
import re

BASE_DIR = Path(__file__).resolve().parent.parent
PROJECT_DIR = BASE_DIR / "projects"


def create_project(topic, language="Hindi", duration="12–15 Minutes"):
    topic = topic.strip()

    if not topic:
        raise ValueError("Documentary topic is required.")

    safe_name = re.sub(r"[^\w-]+", "_", topic, flags=re.UNICODE)[:60]
    project_id = datetime.now().strftime("%Y%m%d_%H%M%S")

    project = {
        "project_id": project_id,
        "topic": topic,
        "language": language,
        "duration": duration,
        "status": "brief_created",
        "created_at": datetime.now().isoformat(),
        "workflow": [
            "Research",
            "Fact Checking",
            "Script Writing",
            "Voiceover",
            "Visual Production",
            "Editing",
            "Quality Check",
            "Final Export"
        ]
    }

    folder = PROJECT_DIR / f"{project_id}_{safe_name}"
    folder.mkdir(parents=True, exist_ok=True)

    project_file = folder / "project.json"
    project_file.write_text(
        json.dumps(project, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    return project
