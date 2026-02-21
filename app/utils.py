import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def load_design_system() -> dict:
    return json.loads((BASE_DIR / "design_system.json").read_text(encoding="utf-8"))