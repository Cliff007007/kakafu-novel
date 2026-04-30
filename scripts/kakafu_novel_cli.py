#!/usr/bin/env python3
"""kakafu-novel CLI — AI 小说生成器。

Author: 卡卡夫的 AI 探险
"""

import json
import sys

import click


def _get_api_config() -> dict:
    """Load API config from .env (loaded automatically by llm.py)."""
    from kakafu_novel.utils.llm import get_api_config
    return get_api_config()


def _progress(msg: str, current: float = 0, total: float = 1):
    """Print progress to stderr."""
    if total > 0:
        pct = int(current / total * 100)
        print(f"[{pct:3d}%] {msg}", file=sys.stderr, flush=True)
    else:
        print(f"       {msg}", file=sys.stderr, flush=True)


@click.group()
def cli():
    """Kakafu Novel — AI 小说生成器"""
    pass


# ── Novel list (scan specified directory) ────────────────────

@cli.group()
def novel():
    """小说管理"""
    pass


@novel.command("list")
@click.argument("path", default=".", required=False)
def novel_list(path):
    """列出指定目录下的所有小说项目"""
    from kakafu_novel.utils.file_utils import find_all_novels

    novels = find_all_novels(path)
    if not novels:
        click.echo(f"目录 {path} 下未找到小说项目。")
        return

    click.echo(f"\n在 {path} 共找到 {len(novels)} 个小说项目：\n")
    for i, n in enumerate(novels, 1):
        status_parts = []
        if n["architecture_generated"]:
            status_parts.append("架构✓")
        if n["blueprint_generated"]:
            status_parts.append("蓝图✓")
        status_str = " ".join(status_parts) if status_parts else "未开始"

        next_info = ""
        if n["next_chapter"]:
            next_info = f"  → 下一章: 第{n['next_chapter']}章"
        else:
            next_info = "  → 已完成"

        click.echo(f"  [{i}] {n['title']}")
        click.echo(f"      {n['topic']}  |  {n['genre']}")
        click.echo(f"      进度: {n['chapters_written']}/{n['chapters_total']} 章  |  {status_str}")
        click.echo(f"      路径: {n['path']}")
        click.echo(f"      {next_info}")
        click.echo("")

    click.echo("选择项目: python3 -m kakafu_novel chapter continue <项目文件路径>")


# ── Project commands ─────────────────────────────────────────────

@cli.group()
def project():
    """管理小说项目"""
    pass


@project.command("new")
@click.option("--title", "-t", required=True, help="小说名称")
@click.option("--topic", required=True, help="题材/主题")
@click.option("--genre", "-g", multiple=True, help="类型（可重复）")
@click.option("--chapters", "-n", default=10, type=int, help="章节数")
@click.option("--word-number", "-w", default=2000, type=int, help="每章字数")
@click.option("--language", default="zh", help="语言（zh/en）")
@click.option("--channel", default="male", help="频道（male/female）")
@click.option("--guidance", "-u", default="", help="补充说明")
@click.option("--output", "-o", required=True, help="输出文件路径（.json）")
def project_new(title, topic, genre, chapters, word_number, language, channel, guidance, output):
    """创建新的小说项目"""
    from kakafu_novel.core.project import create_project
    genre_list = list(genre) if genre else []
    result = create_project(
        title=title, topic=topic, genre=genre_list or "",
        number_of_chapters=chapters, word_number=word_number,
        user_guidance=guidance, language=language, channel=channel,
        output_path=output,
    )
    click.echo(f"项目已创建: {result['path']}")
    click.echo(json.dumps(result["project"], indent=2, ensure_ascii=False))


@project.command("info")
@click.argument("project_file")
def project_info(project_file):
    """显示项目信息"""
    from kakafu_novel.utils import file_utils
    project = file_utils.load_project(project_file)
    info = {
        "title": project.get("title", ""),
        "topic": project.get("topic", ""),
        "genre": project.get("genre", ""),
        "chapters_planned": project.get("numberOfChapters", 0),
        "chapters_written": len(project.get("chapters", {})),
        "architecture_generated": project.get("architectureGenerated", False),
        "blueprint_generated": project.get("blueprintGenerated", False),
        "graph_generated": project.get("graphData", {}).get("graphGenerated", False),
    }
    click.echo(json.dumps(info, indent=2, ensure_ascii=False))


@project.command("list")
@click.argument("directory", default=".", required=False)
def project_list(directory):
    """列出目录下的所有项目"""
    from kakafu_novel.core.project import list_projects
    projects = list_projects(directory)
    if not projects:
        click.echo("未找到项目。")
        return
    for p in projects:
        click.echo(f"  {p['title']:20s}  {p['chapters']:3d} 章节  {p['path']}")


# ── Architecture commands ────────────────────────────────────────

@cli.group()
def architecture():
    """生成小说架构设计"""
    pass


@architecture.command("generate")
@click.argument("project_file")
def architecture_generate(project_file):
    """生成架构设计（核心种子、角色体系、世界观、情节架构）"""
    from kakafu_novel.core.architecture import generate_architecture
    from kakafu_novel.utils import file_utils

    api = _get_api_config()
    project = file_utils.load_project(project_file)

    def on_progress(msg, step, total):
        _progress(msg, step, total)

    project = generate_architecture(project, api, on_progress=on_progress)
    file_utils.save_project(project, project_file)
    click.echo(f"架构设计已保存到 {project_file}")


# ── Blueprint commands ───────────────────────────────────────────

@cli.group()
def blueprint():
    """管理章节蓝图"""
    pass


@blueprint.command("generate")
@click.argument("project_file")
def blueprint_generate(project_file):
    """生成章节蓝图"""
    from kakafu_novel.core.blueprint import generate_chapter_blueprint
    from kakafu_novel.core.blueprint import parse_chapter_blueprint
    from kakafu_novel.utils import file_utils

    api = _get_api_config()
    project = file_utils.load_project(project_file)

    def on_progress(msg, step, total):
        _progress(msg, step, total)

    project = generate_chapter_blueprint(project, api, on_progress=on_progress, project_path=project_file)
    file_utils.save_project(project, project_file)
    click.echo(f"章节蓝图已保存到 {project_file}")

    chapters = parse_chapter_blueprint(project.get("chapterBlueprint", ""))
    click.echo(f"\n共生成 {len(chapters)} 章:")
    for c in chapters:
        click.echo(f"  第{c['number']}章 {c['title']} — {c['position']}")


@blueprint.command("parse")
@click.argument("project_file")
def blueprint_parse(project_file):
    """解析并显示章节蓝图"""
    from kakafu_novel.core.blueprint import parse_chapter_blueprint
    from kakafu_novel.utils import file_utils

    project = file_utils.load_project(project_file)
    chapters = parse_chapter_blueprint(project.get("chapterBlueprint", ""))
    if not chapters:
        click.echo("未找到蓝图。")
        return
    for c in chapters:
        click.echo(f"  第{c['number']}章 {c['title']}")
        click.echo(f"    定位: {c['position']}")
        click.echo(f"    作用: {c['purpose']}")
        click.echo(f"    简述: {c['summary'][:80]}...")


# ── Chapter commands ─────────────────────────────────────────────

@cli.group()
def chapter():
    """生成和管理章节正文"""
    pass


@chapter.command("continue")
@click.argument("project_file")
def chapter_continue(project_file):
    """自动检测下一章序号并生成"""
    from kakafu_novel.core.chapter import generate_chapter
    from kakafu_novel.core.blueprint import parse_chapter_blueprint
    from kakafu_novel.utils import file_utils

    api = _get_api_config()
    project = file_utils.load_project(project_file)
    chapters = project.get("chapters", {})

    if not project.get("chapterBlueprint"):
        click.echo("错误：未生成章节蓝图，请先生成蓝图。")
        return

    # Detect next chapter number
    existing_nums = [int(k) for k in chapters.keys()]
    next_num = max(existing_nums) + 1 if existing_nums else 1
    total = project.get("numberOfChapters", 0)

    if next_num > total:
        click.echo(f"所有章节已完成（共{total}章）。")
        return

    # Show what the next chapter is about
    blueprint_chapters = parse_chapter_blueprint(project["chapterBlueprint"])
    chapter_info = next((c for c in blueprint_chapters if c["number"] == next_num), None)
    if chapter_info:
        click.echo(f"\n即将生成：第{next_num}章 {chapter_info['title']}")
        click.echo(f"  定位: {chapter_info['position']}")
        click.echo(f"  简述: {chapter_info['summary'][:100]}...")
        click.echo("")

    def on_progress(msg, step, total):
        _progress(msg, step, total)

    project = generate_chapter(project, next_num, api, on_progress=on_progress)
    file_utils.save_project(project, project_file)
    click.echo(f"\n第{next_num}章 已生成并保存到 {project_file}")

    # Show remaining chapters
    remaining = total - len(project.get("chapters", {}))
    if remaining > 0:
        click.echo(f"  → 剩余 {remaining} 章未生成")
    else:
        click.echo("  → 所有章节已完成！")


@chapter.command("generate")
@click.argument("project_file")
@click.argument("chapter_number", type=int)
def chapter_generate(project_file, chapter_number):
    """生成单个章节"""
    from kakafu_novel.core.chapter import generate_chapter
    from kakafu_novel.utils import file_utils

    api = _get_api_config()
    project = file_utils.load_project(project_file)

    def on_progress(msg, step, total):
        _progress(msg, step, total)

    project = generate_chapter(project, chapter_number, api, on_progress=on_progress)
    file_utils.save_project(project, project_file)
    click.echo(f"第{chapter_number}章 已保存到 {project_file}")


@chapter.command("batch")
@click.argument("project_file")
@click.option("--from-chapter", "-f", default=1, type=int, help="起始章节")
@click.option("--to-chapter", "-t", type=int, help="结束章节（默认：章节总数）")
def chapter_batch(project_file, from_chapter, to_chapter):
    """批量生成章节"""
    from kakafu_novel.core.chapter import generate_chapter
    from kakafu_novel.utils import file_utils

    api = _get_api_config()
    project = file_utils.load_project(project_file)
    end = to_chapter or project.get("numberOfChapters", 10)

    for num in range(from_chapter, end + 1):
        click.echo(f"\n{'='*50}", file=sys.stderr)
        click.echo(f"正在生成 第{num}章 / 共{end}章", file=sys.stderr)

        def on_progress(msg, step, total):
            _progress(f"[{num}/{end}] {msg}", step, total)

        try:
            project = generate_chapter(project, num, api, on_progress=on_progress)
            file_utils.save_project(project, project_file)
        except Exception as e:
            click.echo(f"第{num}章 生成失败: {e}", err=True)
            break

    click.echo(f"\n批量生成完成。已保存到 {project_file}")


@chapter.command("list")
@click.argument("project_file")
def chapter_list(project_file):
    """列出已生成的章节"""
    from kakafu_novel.utils import file_utils

    project = file_utils.load_project(project_file)
    chapters = project.get("chapters", {})
    if not chapters:
        click.echo("尚未生成章节。")
        return
    for num in sorted(chapters.keys(), key=lambda x: int(x)):
        text = chapters[num]
        preview = text[:100].replace("\n", " ")
        click.echo(f"  第{num}章 ({len(text)} 字): {preview}...")


@chapter.command("enrich")
@click.argument("project_file")
@click.argument("chapter_number", type=int)
@click.option("--target-words", "-w", default=3000, type=int, help="目标字数")
def chapter_enrich(project_file, chapter_number, target_words):
    """扩写章节到目标字数"""
    from kakafu_novel.core.chapter import enrich_chapter
    from kakafu_novel.utils import file_utils

    api = _get_api_config()
    project = file_utils.load_project(project_file)

    def on_progress(msg, step, total):
        _progress(msg, step, total)

    project = enrich_chapter(project, chapter_number, target_words, api, on_progress=on_progress)
    file_utils.save_project(project, project_file)
    click.echo(f"第{chapter_number}章 已扩写。已保存到 {project_file}")


# ── Export commands ──────────────────────────────────────────────

@cli.group()
def export():
    """导出小说"""
    pass


@export.command("markdown")
@click.argument("project_file")
@click.option("--output", "-o", default=None, help="输出文件路径")
def export_markdown(project_file, output):
    """导出为 Markdown 格式"""
    from kakafu_novel.core.export import export_novel
    from kakafu_novel.utils import file_utils

    project = file_utils.load_project(project_file)
    if not output:
        title = project.get("title", "novel")
        output = f"{title}.md"

    result = export_novel(project, output, format="markdown")
    click.echo(f"已导出 {result['chapters']} 章 到 {result['output']}（{result['size']} 字）")


@export.command("text")
@click.argument("project_file")
@click.option("--output", "-o", default=None, help="输出文件路径")
def export_text(project_file, output):
    """导出为纯文本格式"""
    from kakafu_novel.core.export import export_novel
    from kakafu_novel.utils import file_utils

    project = file_utils.load_project(project_file)
    if not output:
        title = project.get("title", "novel")
        output = f"{title}.txt"

    result = export_novel(project, output, format="text")
    click.echo(f"已导出 {result['chapters']} 章 到 {result['output']}（{result['size']} 字）")


# ── Main entry ───────────────────────────────────────────────────

def main():
    cli()


if __name__ == "__main__":
    main()
