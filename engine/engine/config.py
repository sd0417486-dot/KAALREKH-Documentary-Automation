import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

PROJECTS_DIR = BASE_DIR / "projects"
ASSETS_DIR = BASE_DIR / "assets"
OUTPUT_DIR = BASE_DIR / "output"
SCRIPTS_DIR = BASE_DIR / "scripts"
VOICEOVERS_DIR = BASE_DIR / "voiceovers"
RENDERS_DIR = BASE_DIR / "renders"

APP_NAME = "KAALREKH"
APP_VERSION = "1.0.0"

DEFAULT_LANGUAGE = "Hindi"
DEFAULT_DURATION = "12–15 Minutes"

for directory in [
    PROJECTS_DIR,
    ASSETS_DIR,
    OUTPUT_DIR,
    SCRIPTS_DIR,
    VOICEOVERS_DIR,
    RENDERS_DIR,
]:
    directory.mkdir(parents=True, exist_ok=True)
