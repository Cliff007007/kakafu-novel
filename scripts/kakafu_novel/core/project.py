"""Project management for kakafu-novel CLI.

Author: 卡卡夫的 AI 探险
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Optional, Union

from kakafu_novel.utils import file_utils


def create_project(
    title: str,
    topic: str,
    genre: Union[str, list],
    number_of_chapters: int,
    word_number: int,
    user_guidance: str = "",
    language: str = "zh",
    channel: str = "male",
    output_path: Optional[str] = None,
) -> dict:
    """Create a new novel project matching the Vue frontend data model."""
    if isinstance(genre, list):
        genre = " / ".join(genre)

    project = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S"),
        "createdAt": datetime.now().isoformat(),
        "updatedAt": datetime.now().isoformat(),
        "title": title,
        "topic": topic,
        "genre": genre,
        "numberOfChapters": number_of_chapters,
        "wordNumber": word_number,
        "language": language,
        "channel": channel,
        "userGuidance": user_guidance,
        # Architecture data
        "coreSeed": "",
        "characterDynamics": "",
        "worldBuilding": "",
        "plotArchitecture": "",
        "characterState": "",
        # Chapter blueprint
        "chapterBlueprint": "",
        # Chapters content (key: chapter number as string, value: chapter text)
        "chapters": {},
        # Global summary
        "globalSummary": "",
        # Graph data - 关系图谱
        "graphData": {
            "version": 1,
            "generatedAt": None,
            "snapshots": {},
            "audit": {"inconsistencies": [], "lastAuditAt": None},
            "graphGenerated": False,
        },
        # Chapter graphs - 每章独立的关系图谱
        "chapterGraphs": {},
        # Generation status
        "architectureGenerated": False,
        "blueprintGenerated": False,
    }

    if output_path:
        file_utils.save_project(project, output_path)
        return {"project": project, "path": output_path}

    return {"project": project}


def get_project_info(project: dict) -> dict:
    """Get project information summary."""
    chapters = project.get("chapters", {})
    return {
        "id": project.get("id", ""),
        "title": project.get("title", "Untitled"),
        "topic": project.get("topic", ""),
        "genre": project.get("genre", ""),
        "language": project.get("language", "zh"),
        "channel": project.get("channel", "male"),
        "chapters_planned": project.get("numberOfChapters", 0),
        "chapters_written": len(chapters),
        "words_per_chapter": project.get("wordNumber", 0),
        "architecture_generated": project.get("architectureGenerated", False),
        "blueprint_generated": project.get("blueprintGenerated", False),
        "graph_generated": project.get("graphData", {}).get("graphGenerated", False),
        "createdAt": project.get("createdAt", ""),
        "updatedAt": project.get("updatedAt", ""),
    }


def list_projects(directory: str = ".") -> list[dict]:
    """List all projects in a directory."""
    projects = []
    path = Path(directory)

    if not path.exists():
        return []

    for file in path.glob("*.json"):
        try:
            project = json.loads(file.read_text(encoding="utf-8"))
            projects.append({
                "id": project.get("id", ""),
                "title": project.get("title", "Untitled"),
                "topic": project.get("topic", ""),
                "genre": project.get("genre", ""),
                "chapters": len(project.get("chapters", {})),
                "path": str(file),
                "updatedAt": project.get("updatedAt", ""),
            })
        except (json.JSONDecodeError, KeyError):
            continue

    return sorted(projects, key=lambda p: p.get("updatedAt", ""), reverse=True)
