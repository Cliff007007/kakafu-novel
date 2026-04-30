"""File utilities for kakafu-novel CLI.

Author: 卡卡夫的 AI 探险
"""

import json
import os
from pathlib import Path


def load_project(path: str) -> dict:
    """Load a project from JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_project(project: dict, path: str) -> None:
    """Save project to JSON file with file locking."""
    path_obj = Path(path)
    os.makedirs(path_obj.parent, exist_ok=True)

    if not path_obj.exists():
        with open(path, "w", encoding="utf-8") as f:
            json.dump(project, f, ensure_ascii=False, indent=2)
        return

    try:
        f = open(path, "r+", encoding="utf-8")
    except FileNotFoundError:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(project, f, ensure_ascii=False, indent=2)
        return

    with f:
        locked = False
        try:
            import fcntl
            fcntl.flock(f.fileno(), fcntl.LOCK_EX)
            locked = True
        except (ImportError, OSError):
            pass

        try:
            f.seek(0)
            f.truncate()
            json.dump(project, f, ensure_ascii=False, indent=2)
            f.flush()
        finally:
            if locked:
                import fcntl
                fcntl.flock(f.fileno(), fcntl.LOCK_UN)


def find_all_novels(path: str) -> list[dict]:
    """Find all novel projects in a specified directory."""
    novels = []
    seen = set()
    root = Path(path)

    if not root.exists() or not root.is_dir():
        return novels

    # Only search 2 levels deep
    for pattern in ["*.json", "*/*.json", "*/*/*.json"]:
        for file in root.glob(pattern):
            if str(file) in seen:
                continue
            try:
                data = json.loads(file.read_text(encoding="utf-8", errors="strict"))
                if "title" in data and "chapterBlueprint" in data:
                    seen.add(str(file))
                    chapters = data.get("chapters", {})
                    total = data.get("numberOfChapters", 0)
                    next_chapter = len(chapters) + 1
                    novels.append({
                        "title": data.get("title", "Untitled"),
                        "topic": data.get("topic", ""),
                        "genre": data.get("genre", ""),
                        "path": str(file),
                        "chapters_written": len(chapters),
                        "chapters_total": total,
                        "next_chapter": next_chapter if next_chapter <= total else None,
                        "architecture_generated": data.get("architectureGenerated", False),
                        "blueprint_generated": data.get("blueprintGenerated", False),
                        "updatedAt": data.get("updatedAt", ""),
                    })
            except (json.JSONDecodeError, KeyError, UnicodeDecodeError):
                continue

    return sorted(novels, key=lambda x: x.get("updatedAt", ""), reverse=True)
