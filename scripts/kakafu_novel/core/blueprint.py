"""Chapter blueprint management — adapted from Vue frontend src/api/generator.js.

Author: 卡卡夫的 AI 探险
"""

import re

from kakafu_novel.utils import llm
from kakafu_novel.utils import prompts


def parse_chapter_blueprint(blueprint: str) -> list[dict]:
    """Parse chapter blueprint into structured data."""
    if not blueprint:
        return []

    chapters = []
    # Match: 第X章 标题 - description or 第X章 标题
    pattern = r"第\s*(\d+)\s*章\s*[-–—]?\s*(.+?)(?=\n|第\s*\d+\s*章|$)"

    for match in re.finditer(pattern, blueprint):
        chapter_num = int(match.group(1))
        title = match.group(2).strip()

        # Extract fields from chapter section
        chapter_section = _get_chapter_section(blueprint, chapter_num)

        chapters.append({
            "number": chapter_num,
            "title": title,
            "position": _extract_field(chapter_section, "本章定位"),
            "purpose": _extract_field(chapter_section, "核心作用"),
            "suspense": _extract_field(chapter_section, "悬念密度"),
            "foreshadowing": _extract_field(chapter_section, "伏笔操作"),
            "twistLevel": _extract_field(chapter_section, "认知颠覆"),
            "summary": _extract_field(chapter_section, "本章简述"),
        })

    return chapters


def _get_chapter_section(blueprint: str, chapter_num: int) -> str:
    """Get the text section for a specific chapter."""
    pattern = rf"第\s*{chapter_num}\s*章.*?(?=第\s*{chapter_num + 1}\s*章|$)"
    match = re.search(pattern, blueprint, re.DOTALL)
    return match.group(0) if match else ""


def _extract_field(text: str, field_name: str) -> str:
    """Extract field value from text."""
    pattern = rf"{field_name}[：:]\s*(.+?)(?=\n|$)"
    match = re.search(pattern, text)
    return match.group(1).strip() if match else ""


def _format_genre(genre) -> str:
    if isinstance(genre, list):
        return " / ".join(genre)
    return genre or ""


def generate_chapter_blueprint(
    project: dict,
    api_config: dict,
    on_progress: callable = None,
    project_path: str = None,
) -> dict:
    """Generate chapter blueprint with chunked generation."""
    number_of_chapters = project.get("numberOfChapters", 10)
    user_guidance = project.get("userGuidance", "")
    language = project.get("language", "zh")
    channel = project.get("channel", "male")
    genre_str = _format_genre(project.get("genre", ""))

    # Build novel architecture text (matching Vue frontend)
    novel_architecture = f"""
#=== 0) 小说设定 ===
主题：{project.get('topic', '')}，类型：{genre_str}，篇幅：约{number_of_chapters}章（每章{project.get('wordNumber', 2000)}字）
语言：{'中文' if language == 'zh' else 'English'}，频道：{'男频' if channel == 'male' else '女频'}

#=== 1) 核心种子 ===
{project.get('coreSeed', '')}

#=== 2) 角色动力学 ===
{project.get('characterDynamics', '')}

#=== 3) 世界观 ===
{project.get('worldBuilding', '')}

#=== 4) 三幕式情节架构 ===
{project.get('plotArchitecture', '')}
"""

    # Calculate chunk size (same formula as Vue frontend)
    tokens_per_chapter = 200
    max_tokens = api_config.get("max_tokens", 8192)
    chunk_size = max(1, min(int(max_tokens / tokens_per_chapter / 10) * 10 - 10, number_of_chapters))

    blueprint = project.get("chapterBlueprint", "")

    # Parse existing chapters
    existing_chapters = parse_chapter_blueprint(blueprint)
    max_existing = max([c["number"] for c in existing_chapters]) if existing_chapters else 0
    current_start = max_existing + 1

    # Base params matching Vue frontend's baseParams
    base_params = {
        "userGuidance": user_guidance,
        "novelArchitecture": novel_architecture,
        "numberOfChapters": number_of_chapters,
        "language": language,
        "channel": channel,
        "genre": genre_str,
    }

    def _save():
        """Save intermediate result to disk if path given."""
        if project_path:
            from kakafu_novel.utils import file_utils
            file_utils.save_project(project, project_path)

    def progress(msg: str, current: int = 0, total: int = number_of_chapters):
        if on_progress:
            on_progress(msg, current, total)

    if chunk_size >= number_of_chapters and not blueprint:
        # Single shot generation
        progress(f"Generating chapter outline (1-{number_of_chapters})...", 0, number_of_chapters)
        blueprint = llm.clean_response(llm.chat_completion(api_config, prompts.chapter_blueprint_prompt(base_params)))
        project["chapterBlueprint"] = blueprint
        project["blueprintGenerated"] = True
        _save()
    else:
        # Chunked generation with intermediate save
        while current_start <= number_of_chapters:
            current_end = min(current_start + chunk_size - 1, number_of_chapters)
            progress(f"Generating chapter outline ({current_start}-{current_end})...",
                     current_start - 1, number_of_chapters)

            # Limit existing blueprint to last 100 chapters
            limited_blueprint = _limit_blueprint(blueprint, 100)

            chunk_result = llm.clean_response(llm.chat_completion(api_config, prompts.chunked_chapter_blueprint_prompt({
                **base_params,
                "chapterList": limited_blueprint,
                "startChapter": current_start,
                "endChapter": current_end,
            })))

            if chunk_result:
                blueprint = f"{blueprint}\n\n{chunk_result}" if blueprint else chunk_result
                # Save intermediate result so progress survives interruptions
                project["chapterBlueprint"] = blueprint
                _save()

            current_start = current_end + 1

    progress("Chapter blueprint generation complete!", number_of_chapters, number_of_chapters)
    project["blueprintGenerated"] = True
    return project


def _limit_blueprint(blueprint: str, limit: int = 100) -> str:
    """Limit chapter blueprint to recent chapters."""
    if not blueprint:
        return ""
    pattern = r"(第\s*\d+\s*章.*?)(?=第\s*\d+\s*章|$)"
    chapters = re.findall(pattern, blueprint, re.DOTALL)
    if len(chapters) <= limit:
        return blueprint
    return "".join(chapters[-limit:])


def generate_blueprint_with_save(
    project_path: str,
    api_config: dict,
    on_progress: callable = None,
) -> dict:
    """Generate blueprint and save to file."""
    from kakafu_novel.utils import file_utils
    project = file_utils.load_project(project_path)
    project = generate_chapter_blueprint(project, api_config, on_progress, project_path)
    file_utils.save_project(project, project_path)
    return project
