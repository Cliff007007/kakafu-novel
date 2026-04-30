# Kakafu Novel — AI 小说生成器

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**卡卡夫的 AI 探险**

使用 AI 辅助生成完整小说的 CLI 工具。支持中文/英文、男频/女频、多种小说类型，一键生成从架构设计到章节正文的完整内容。

## ✨ 功能

- **架构设计**：核心种子 → 角色体系 → 角色状态 → 世界观 → 情节架构（支持断点续写）
- **章节蓝图**：逐章大纲，包含定位、悬念密度、伏笔操作、认知颠覆等维度
- **章节正文**：首章/后续章节独立提示词，蓝图合规检查，角色状态追踪
- **导出**：Markdown / 纯文本格式导出
- **多语言**：中文 / 英文
- **多频道**：男频 / 女频
- **多类型**：都市、仙侠、玄幻、科幻、言情、悬疑、武侠、历史、恐怖、喜剧、冒险等

## 🚀 快速开始

### 安装

```bash
git clone https://github.com/Cliff007007/kakafu-novel.git
cd kakafu-novel
pip install -e .
```

或无需安装，直接运行：

```bash
cd scripts
python3 -m kakafu_novel --help
```

### 配置 API

在 `kakafu-novel/` 根目录创建 `.env` 文件：

```bash
cp .env.example .env
# 编辑 .env 文件，填入你的 OpenAI 兼容 API 信息
```

```ini
KAKAFU_API_BASE=https://your-api-base-url/v1
KAKAFU_API_KEY=your-api-key
KAKAFU_MODEL=your-model-name
KAKAFU_TEMPERATURE=0.8
KAKAFU_MAX_TOKENS=8192
```

> 支持任何 OpenAI 兼容的 API（OpenAI、DeepSeek、智谱、通义千问等）

### 使用流程

**流水线：创建项目 → 架构设计 → 章节蓝图 → 章节正文 → 导出**

#### 1. 创建项目

```bash
cd scripts
python3 -m kakafu_novel project new \
  -t "星辰诀" --topic "修真成长" \
  -g 玄幻 -g 冒险 \
  -n 10 -w 2000 \
  --language zh --channel male \
  -u "主角从凡人开始的修真之旅" \
  -o project.json
```

#### 2. 架构设计

```bash
python3 -m kakafu_novel architecture generate project.json
```

依次生成 5 步：核心种子 → 角色体系 → 角色状态 → 世界观 → 情节架构。已生成的步骤自动跳过。

#### 3. 章节蓝图

```bash
python3 -m kakafu_novel blueprint generate project.json
```

创建逐章大纲。章节数超过 token 预算时自动分块生成。

#### 4. 章节正文

```bash
# 自动续写下一章（推荐）
python3 -m kakafu_novel chapter continue project.json

# 指定章节
python3 -m kakafu_novel chapter generate project.json 1

# 批量生成
python3 -m kakafu_novel chapter batch project.json -f 1 -t 10

# 列出已生成章节
python3 -m kakafu_novel chapter list project.json

# 扩写章节到目标字数
python3 -m kakafu_novel chapter enrich project.json 1 -w 3000
```

#### 5. 导出

```bash
python3 -m kakafu_novel export markdown project.json -o novel.md
python3 -m kakafu_novel export text project.json -o novel.txt
```

#### 列出所有小说项目

```bash
# 默认搜索当前目录及子目录（最多2层）
python3 -m kakafu_novel novel list

# 搜索指定目录
python3 -m kakafu_novel novel list /path/to/novels
```

## 📖 项目文件结构

```
scripts/
├── kakafu_novel_cli.py      # CLI 入口
├── setup.py                 # pip 安装配置
└── kakafu_novel/
    ├── __init__.py
    ├── __main__.py
    ├── core/
    │   ├── project.py        # 项目数据模型
    │   ├── architecture.py   # 架构设计生成
    │   ├── blueprint.py      # 章节蓝图
    │   ├── chapter.py        # 章节生成
    │   └── export.py         # 导出工具
    └── utils/
        ├── llm.py            # LLM API 封装（支持重试）
        ├── prompts.py        # 提示词模板（支持中/英文 × 男/女频 × 多类型）
        └── file_utils.py     # JSON 持久化（带文件锁）
```

## 🔧 技术特性

- **断点续写**：所有生成步骤都支持中断后继续，不浪费已完成的 API 调用
- **中间保存**：长任务（如蓝图生成）每完成一个 chunk 就自动保存
- **自动重试**：API 网络异常时自动重试（最多 3 次，指数退避）
- **蓝图合规检查**：每章生成后自动检查是否偏离大纲
- **角色状态追踪**：自动更新角色物品、能力、关系变化
- **风格指南注入**：针对不同语言/频道/类型自动匹配写作风格提示

## 📝 提示词系统

每个提示词都针对语言（中文/英文）和频道（男频/女频）做了专门优化，并注入风格指南：

| 阶段 | 中文 | 英文 |
|------|------|------|
| 核心种子 | ✓ | ✓ |
| 角色体系 | ✓ | ✓ |
| 世界观 | ✓ | ✓ |
| 情节架构 | ✓ | ✓ |
| 章节蓝图 | ✓ | ✓ |
| 首章正文 | ✓ | ✓ |
| 后续章节 | ✓ | ✓ |
| 章节扩写 | ✓ | ✓ |

## 📋 完整命令参考

见 [references/command-reference.md](references/command-reference.md)

## 📜 License

MIT

## 👤 Author

卡卡夫的 AI 探险
