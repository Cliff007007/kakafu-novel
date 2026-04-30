"""Export functionality for kakafu-novel CLI.

Author: 卡卡夫的 AI 探险
"""

from kakafu_novel.core import blueprint as bp_module


def export_to_text(project: dict) -> str:
    """Export novel to plain text format."""
    lines = []
    lines.append(f"《{project.get('title', 'Untitled')}》")
    lines.append("")
    lines.append(f"类型：{project.get('genre', '')}")
    lines.append(f"主题：{project.get('topic', '')}")
    lines.append("")
    lines.append("=" * 50)
    lines.append("")

    chapters = project.get("chapters", {})
    chapter_nums = sorted(chapters.keys(), key=lambda x: int(x))
    blueprint_chapters = bp_module.parse_chapter_blueprint(project.get("chapterBlueprint", ""))

    for num_str in chapter_nums:
        num = int(num_str)
        info = next((c for c in blueprint_chapters if c["number"] == num), None)
        title = info["title"] if info else f"第{num}章"
        lines.append(f"第{num}章 {title}")
        lines.append("")
        lines.append(chapters[num_str])
        lines.append("")
        lines.append("-" * 30)
        lines.append("")

    return "\n".join(lines)


def export_to_markdown(project: dict) -> str:
    """Export novel to Markdown format."""
    lines = []
    lines.append(f"# {project.get('title', 'Untitled')}")
    lines.append("")
    lines.append(f"> **类型**：{project.get('genre', '')}")
    lines.append(f"> **主题**：{project.get('topic', '')}")
    lines.append("")
    lines.append("---")
    lines.append("")

    chapters = project.get("chapters", {})
    chapter_nums = sorted(chapters.keys(), key=lambda x: int(x))
    blueprint_chapters = bp_module.parse_chapter_blueprint(project.get("chapterBlueprint", ""))

    for num_str in chapter_nums:
        num = int(num_str)
        info = next((c for c in blueprint_chapters if c["number"] == num), None)
        title = info["title"] if info else f"第{num}章"
        lines.append(f"## 第{num}章 {title}")
        lines.append("")
        lines.append(chapters[num_str])
        lines.append("")

    return "\n".join(lines)


def export_novel(project: dict, output_path: str, format: str = "markdown") -> dict:
    """Export novel to file."""
    if format == "text":
        content = export_to_text(project)
    elif format == "markdown":
        content = export_to_markdown(project)
    else:
        raise ValueError(f"Unsupported format: {format}")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    return {
        "output": output_path,
        "format": format,
        "size": len(content),
        "chapters": len(project.get("chapters", {})),
    }


def export_with_project_path(project_path: str, output_path: str, format: str = "markdown") -> dict:
    """Export novel from project file."""
    from kakafu_novel.utils import file_utils
    project = file_utils.load_project(project_path)
    return export_novel(project, output_path, format)
