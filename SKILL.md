---
name: kakafu-novel
description: AI 小说生成器。通过 OpenAI 兼容的 LLM API 生成完整的小说项目，包括架构设计、章节蓝图和章节正文。当用户说"帮我写小说"、想要生成小说、创建章节大纲、写章节内容、导出小说为 Markdown/文本时，请使用此技能。即使用户没有明确提到工具名称，只要涉及小说创作、故事生成、章节规划、角色设定、世界观构建等创作类任务，都应使用此技能。
compatibility: python>=3.9, click>=8.0, requests>=2.28
---

# Kakafu Novel — AI 小说生成器

## 用途

使用 AI 辅助生成完整小说，流水线为：
**创建项目 → 架构设计 → 章节蓝图 → 章节正文 → 导出**

所有状态持久化在单个 JSON 项目文件中。每一步可基于已有进度续写。

## 触发条件

- 用户说"帮我写小说"或想要创作小说
- 用户想生成章节大纲或蓝图
- 用户想让 AI 撰写故事章节
- 用户想将小说导出为 Markdown 或文本
- 用户进行创意小说写作、故事规划、角色/世界观构建

## 工作流

用户要求生成小说时，按以下步骤依次执行：

### 第 1 步：创建项目

向用户询问：书名、题材、类型、章节数、每章字数、语言（中文/英文）、频道（男频/女频）、以及任何补充说明。

```bash
cd scripts && python3 -m kakafu_novel project new \
  -t "星辰诀" --topic "修真成长" \
  -g 玄幻 [-g 冒险 ...] \
  -n 10 -w 2000 \
  --language zh --channel male \
  -u "用户补充说明" \
  -o project.json
```

### 第 2 步：生成架构设计

依次生成核心种子、角色体系、世界观、三幕式情节架构。需要 5 次 API 调用。

```bash
python3 -m kakafu_novel architecture generate project.json
```

支持断点续写——已生成的步骤会自动跳过。

### 第 3 步：生成章节蓝图

创建逐章大纲，包含章节标题、定位（核心/过渡/高潮）、悬念密度、伏笔操作、认知颠覆、本章简述。

```bash
python3 -m kakafu_novel blueprint generate project.json
```

章节数超过模型 token 预算时自动分块生成。

### 第 4 步：生成章节正文

逐章或批量生成。每章生成包含：
1. 正文撰写（首章用首章提示，后续章节带上一章上下文）
2. 蓝图合规检查（检测是否偏离大纲）
3. 全局摘要更新
4. 角色状态更新（追踪角色变化）

```bash
# 自动检测下一章序号并生成（推荐）
python3 -m kakafu_novel chapter continue project.json

# 指定章节生成
python3 -m kakafu_novel chapter generate project.json 1

# 批量生成
python3 -m kakafu_novel chapter batch project.json --from-chapter 1 --to-chapter 10
```

**续写已有项目：**

如果用户之前已写过小说，先列出所有小说项目让用户选择：

```bash
# 列出所有小说项目（自动搜索常用目录）
python3 -m kakafu_novel novel list

# 指定额外搜索目录
python3 -m kakafu_novel novel list -d /some/path
```

找到目标项目后，用 `chapter continue` 自动续写下一章：

```bash
python3 -m kakafu_novel chapter continue /path/to/project.json
```

### 第 5 步：导出

```bash
python3 -m kakafu_novel export markdown project.json -o novel.md
python3 -m kakafu_novel export text project.json -o novel.txt
```

## API 配置

使用前需在技能根目录（`kakafu-novel/`）创建 `.env` 文件，复制 `.env.example` 并填写：

```
cp .env.example .env
# 编辑 .env 文件填入你的 API 信息
```

`.env` 文件格式：
```
KAKAFU_API_BASE=https://your-api-base-url/v1
KAKAFU_API_KEY=your-api-key
KAKAFU_MODEL=your-model-name
KAKAFU_TEMPERATURE=0.8
KAKAFU_MAX_TOKENS=8192
```

## 支持类型

都市、仙侠、玄幻、科幻、言情、悬疑、游戏、历史、武侠、恐怖、喜剧、戏剧、冒险。多个类型可重复使用 `-g` 参数组合。

## 文件结构

完整命令参考见 `references/command-reference.md`。

```
scripts/
├── kakafu_novel_cli.py      # CLI 入口
├── setup.py                 # pip 安装配置
└── kakafu_novel/
    ├── core/
    │   ├── project.py        # 项目数据模型
    │   ├── architecture.py   # 架构设计生成
    │   ├── blueprint.py      # 章节蓝图
    │   ├── chapter.py        # 章节生成
    │   └── export.py         # 导出工具
    └── utils/
        ├── llm.py            # LLM API 封装
        ├── prompts.py        # 提示词模板
        └── file_utils.py     # JSON 持久化（带文件锁）
```
