from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PROJECTS_DIR = BASE_DIR / "projects"
ASSETS_DIR = BASE_DIR / "assets"
OUTPUT_DIR = BASE_DIR / "output"
SCRIPTS_DIR = BASE_DIR / "scripts"
VOICEOVERS_DIR = BASE_DIR / "voiceovers"
RENDERS_DIR = BASE_DIR / "renders"

for path in (PROJECTS_DIR, ASSETS_DIR, OUTPUT_DIR, SCRIPTS_DIR, VOICEOVERS_DIR, RENDERS_DIR):
    path.mkdir(parents=True, exist_ok=True)
