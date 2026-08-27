from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEMORY_DIR = ROOT / "memory"
MEMORY_FILE = MEMORY_DIR / "MEMORY.md"

MEMORY_DIR.mkdir(exist_ok=True)

if not MEMORY_FILE.exists():
    MEMORY_FILE.write_text(
        "# Manish AI Memory\n\n"
        "## User\n\n"
        "## Preferences\n\n"
        "## Projects\n\n"
        "## Important Information\n\n",
        encoding="utf-8"
    )
