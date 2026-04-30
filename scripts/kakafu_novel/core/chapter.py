"""Chapter generation — adapted from Vue frontend src/api/generator.js.

Author: 卡卡夫的 AI 探险
"""

import re

from kakafu_novel.core import blueprint as bp_module
from kakafu_novel.utils import llm
from kakafu_novel.utils import prompts


def _format_genre(genre) -> str:
    if isinstance(genre, list):
        return " / ".join(genre)
    return genre or ""


def _extract_names_from_text(text: str) -> list:
    """Extract potential Chinese character names from text."""
    if not text:
        return []
    patterns = [
        r'[一-龥]{2,4}(?=\s*(?:说|道|问|答|笑|哭|看|想|走|跑|站|坐|躺|握|拿|放|穿|戴|吃|喝|住|在|是|有|无|去|来|到|从|向|与|和|跟|对|被|把|让|给|叫|称|喊|唤))',
        r'[一-龥]{2,4}(?=\s*[，。！？；：])',
    ]
    names = set()
    for pattern in patterns:
        names.update(re.findall(pattern, text))
    non_names = {'这', '那', '什么', '怎么', '为什么', '哪里', '谁', '多少', '可以', '可能', '应该', '必须', '需要', '觉得', '知道', '看见', '开始', '结束', '继续', '虽然', '但是', '因为', '所以', '如果', '首先', '然后', '最后', '终于', '突然', '立刻', '马上', '现在', '以后', '一直', '总是'}
    return [n for n in names if n not in non_names and len(n) >= 2]


def _detect_new_characters(chapter_summary: str, current_state: str, character_dynamics: str) -> dict:
    """Detect new characters from chapter summary."""
    summary_names = _extract_names_from_text(chapter_summary)
    # Extract names from existing state using more robust pattern
    existing_pattern = r'^[\s]*([一-龥]{2,4})[\s]*(?:[（(][^）)][）)])?[\s]*[：:]'
    existing_names = set(re.findall(existing_pattern, current_state, re.MULTILINE))
    new_names = [n for n in summary_names if n not in existing_names]

    new_characters = {}
    for name in new_names:
        # Try to extract preset from character dynamics
        pat = rf'{re.escape(name)}[\s\S]*?(?=\n\s*[一-龥]{{2,4}}[\s]*[：:]|$)'
        m = re.search(pat, character_dynamics)
        if m:
            preset = m.group(0).strip()[:500]
            new_characters[name] = preset
    return new_characters


def _detect_scene_constraints(chapter_summary: str) -> dict:
    """Detect scene location constraints from chapter summary."""
    location_patterns = [
        r'在\s*[一-龥]{2,8}[，。]',
        r'来到\s*[一-龥]{2,8}[，。]',
        r'进入\s*[一-龥]{2,8}[，。]',
        r'前往\s*[一-龥]{2,8}[，。]',
        r'返回\s*[一-龥]{2,8}[，。]',
        r'回到\s*[一-龥]{2,8}[，。]',
    ]
    for pattern in location_patterns:
        match = re.search(pattern, chapter_summary)
        if match:
            loc = match.group(0)
            for word in ['在', '来到', '进入', '前往', '返回', '回到', '，', '。', ' ']:
                loc = loc.replace(word, '')
            return {"scene_location": loc.strip()}
    return {"scene_location": ""}


def generate_chapter(
    project: dict,
    chapter_number: int,
    api_config: dict,
    on_progress: callable = None,
) -> dict:
    """Generate a single chapter with blueprint compliance checking."""
    chapters = bp_module.parse_chapter_blueprint(project.get("chapterBlueprint", ""))
    chapter_info = next((c for c in chapters if c["number"] == chapter_number), None)

    if not chapter_info:
        raise ValueError(f"Chapter {chapter_number} not found in blueprint")

    next_info = next((c for c in chapters if c["number"] == chapter_number + 1), None)
    if not next_info:
        next_info = {
            "title": "(未定)", "position": "过渡章节", "purpose": "承上启下",
            "suspense": "中等", "foreshadowing": "无特殊伏笔",
            "twistLevel": "★☆☆☆☆", "summary": "衔接过渡内容",
        }

    # Build novel setting
    novel_setting = f"""
小说类型：{_format_genre(project.get('genre', ''))}
语言：{'中文' if project.get('language', 'zh') == 'zh' else 'English'}
频道：{'男频' if project.get('channel', 'male') == 'male' else '女频'}

核心种子：{project.get('coreSeed', '')}

角色体系：{project.get('characterDynamics', '')}

世界观：{project.get('worldBuilding', '')}
"""

    # Detect new characters and scene constraints
    new_chars = _detect_new_characters(
        chapter_info["summary"],
        project.get("characterState", ""),
        project.get("characterDynamics", ""),
    )
    scene = _detect_scene_constraints(chapter_info["summary"])

    # Format new characters text
    new_chars_text = ""
    if new_chars:
        new_chars_text = "\n【新出场角色】（必须严格按照以下设定描写！）\n"
        for name, preset in new_chars.items():
            new_chars_text += f"{name}：\n{preset}\n\n"
        new_chars_text += "⚠️ 以上角色的身份、场景设定必须严格遵循，不得擅自修改！\n"

    # Format scene constraints
    scene_text = ""
    if scene["scene_location"]:
        scene_text = f"\n【场景约束】本章节场景为【{scene['scene_location']}】，必须在此场景内展开剧情！\n"

    def progress(msg: str, step: int = 0, total: int = 5):
        if on_progress:
            on_progress(msg, step, total)

    # Common params for both first and next draft (matching Vue frontend)
    genre_str = _format_genre(project.get("genre", ""))
    language = project.get("language", "zh")
    channel = project.get("channel", "male")

    common_draft_params = {
        "chapterNumber": chapter_number,
        "chapterTitle": chapter_info["title"],
        "chapterRole": chapter_info["position"],
        "chapterPurpose": chapter_info["purpose"],
        "suspenseLevel": chapter_info["suspense"],
        "foreshadowing": chapter_info["foreshadowing"],
        "plotTwistLevel": chapter_info["twistLevel"],
        "chapterSummary": chapter_info["summary"],
        "wordNumber": project.get("wordNumber", 2000),
        "language": language,
        "channel": channel,
        "genre": genre_str,
        "newCharacters": new_chars_text,
        "sceneConstraints": scene_text,
    }

    if chapter_number == 1:
        prompt = prompts.first_chapter_draft_prompt({
            **common_draft_params,
            "novelSetting": novel_setting,
            "userGuidance": project.get("userGuidance", ""),
            "nextChapterNumber": chapter_number + 1,
            "nextChapterTitle": next_info["title"],
            "nextChapterRole": next_info["position"],
            "nextChapterPurpose": next_info["purpose"],
            "nextChapterSummary": next_info["summary"],
        })
    else:
        prev_chapter = project.get("chapters", {}).get(str(chapter_number - 1), "")
        prev_excerpt = prev_chapter[-800:] if prev_chapter else "(无前章内容)"

        prompt = prompts.next_chapter_draft_prompt({
            **common_draft_params,
            "globalSummary": project.get("globalSummary", "(暂无前文摘要)"),
            "previousChapterExcerpt": prev_excerpt,
            "characterState": project.get("characterState", "(暂无角色状态)"),
            "userGuidance": project.get("userGuidance", ""),
            "shortSummary": "",
            "nextChapterNumber": chapter_number + 1,
            "nextChapterTitle": next_info["title"],
            "nextChapterRole": next_info["position"],
            "nextChapterPurpose": next_info["purpose"],
            "nextSuspenseLevel": next_info.get("suspense", "中等"),
            "nextForeshadowing": next_info.get("foreshadowing", "无特殊伏笔"),
            "nextPlotTwistLevel": next_info.get("twistLevel", "★☆☆☆☆"),
            "nextChapterSummary": next_info["summary"],
        })

    # Generate chapter text
    chapter_text = llm.clean_response(
        llm.chat_completion(api_config, prompt)
    )
    progress(f"Chapter {chapter_number} draft generated", 2, 5)

    # Blueprint compliance check
    progress("Checking blueprint compliance...", 3, 5)
    check_result = llm.clean_response(llm.chat_completion(api_config, prompts.blueprint_check_prompt({
        "chapterText": chapter_text,
        "chapterSummary": chapter_info["summary"],
        "chapterTitle": chapter_info["title"],
        "language": language,
    })))

    if "严重偏离" in check_result or "完全偏离" in check_result:
        print(f"\n⚠️ Blueprint deviation warning - Chapter {chapter_number} 《{chapter_info['title']}》")
        print(check_result)

    # Finalize: update summary and character state
    progress("Updating global summary...", 4, 5)
    new_summary = llm.clean_response(llm.chat_completion(api_config, prompts.summary_prompt({
        "chapterText": chapter_text,
        "globalSummary": project.get("globalSummary", ""),
        "language": language,
    })))

    progress("Updating character state...", 4.5, 5)
    new_char_state = llm.clean_response(llm.chat_completion(api_config, prompts.update_character_state_prompt({
        "chapterText": chapter_text,
        "oldState": project.get("characterState", ""),
        "language": language,
    })))

    # Update project
    if "chapters" not in project:
        project["chapters"] = {}
    project["chapters"][str(chapter_number)] = chapter_text
    project["globalSummary"] = new_summary or project.get("globalSummary", "")
    project["characterState"] = new_char_state or project.get("characterState", "")

    progress(f"Chapter {chapter_number} complete!", 5, 5)
    return project


def generate_chapter_with_save(
    project_path: str,
    chapter_number: int,
    api_config: dict,
    on_progress: callable = None,
) -> dict:
    """Generate chapter and save to file."""
    from kakafu_novel.utils import file_utils
    project = file_utils.load_project(project_path)
    project = generate_chapter(project, chapter_number, api_config, on_progress)
    file_utils.save_project(project, project_path)
    return project


def enrich_chapter(
    project: dict,
    chapter_number: int,
    target_words: int,
    api_config: dict,
    on_progress: callable = None,
) -> dict:
    """Enrich/expand a chapter to target word count."""
    chapters = project.get("chapters", {})
    chapter_text = chapters.get(str(chapter_number), "")

    if not chapter_text:
        raise ValueError(f"Chapter {chapter_number} not found")

    language = project.get("language", "zh")
    progress("Enriching chapter...", 0, 1) if on_progress else None
    enriched = llm.clean_response(llm.chat_completion(api_config, prompts.enrich_chapter_prompt({
        "chapterText": chapter_text,
        "wordNumber": target_words,
        "language": language,
    })))
    project["chapters"][str(chapter_number)] = enriched or chapter_text
    progress("Enrichment complete", 1, 1) if on_progress else None
    return project


def finalize_chapter(
    project: dict,
    chapter_number: int,
    chapter_text: str,
    api_config: dict,
    on_progress: callable = None,
) -> dict:
    """Finalize chapter — update summary and character state (matching Vue frontend finalizeChapter)."""
    language = project.get("language", "zh")
    progress("Updating global summary...", 1, 3) if on_progress else None
    new_summary = llm.clean_response(llm.chat_completion(api_config, prompts.summary_prompt({
        "chapterText": chapter_text,
        "globalSummary": project.get("globalSummary", ""),
        "language": language,
    })))

    progress("Updating character state...", 2, 3) if on_progress else None
    new_char_state = llm.clean_response(llm.chat_completion(api_config, prompts.update_character_state_prompt({
        "chapterText": chapter_text,
        "oldState": project.get("characterState", ""),
        "language": language,
    })))

    project["globalSummary"] = new_summary or project.get("globalSummary", "")
    project["characterState"] = new_char_state or project.get("characterState", "")
    progress("Chapter finalized", 3, 3) if on_progress else None
    return project
