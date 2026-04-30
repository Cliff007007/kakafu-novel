# Kakafu Novel — 完整命令参考

## API 配置

使用前需在技能根目录创建 `.env` 文件（参考 `.env.example`）：

```
KAKAFU_API_BASE=https://your-api-base-url/v1
KAKAFU_API_KEY=your-api-key
KAKAFU_MODEL=your-model-name
KAKAFU_TEMPERATURE=0.8
KAKAFU_MAX_TOKENS=8192
```

## 小说列表

```
python3 -m kakafu_novel novel list [目录路径]
```

列出指定目录下的所有小说项目（默认当前目录）。显示标题、题材、进度、下一章序号等信息。

## 项目

```
python3 -m kakafu_novel project new -t 书名 --topic 题材 [-g 类型...] [-n 章节数] [-w 每章字数] [--language zh|en] [--channel male|female] [-u 补充说明] -o 输出文件.json
python3 -m kakafu_novel project info 项目文件.json
python3 -m kakafu_novel project list [目录]
```

## 架构设计

```
python3 -m kakafu_novel architecture generate 项目文件.json
```

依次生成 5 步：核心种子 → 角色体系 → 角色状态 → 世界观 → 三幕式情节架构。支持断点续写，已生成的步骤自动跳过。

## 章节蓝图

```
python3 -m kakafu_novel blueprint generate 项目文件.json
python3 -m kakafu_novel blueprint parse 项目文件.json
```

根据 token 预算分块生成章节大纲。解析已有蓝图，显示章节列表及其定位、作用、简述。

## 章节正文

```
python3 -m kakafu_novel chapter generate 项目文件.json 章节号
python3 -m kakafu_novel chapter batch 项目文件.json [-f 起始章节] [-t 结束章节]
python3 -m kakafu_novel chapter list 项目文件.json
python3 -m kakafu_novel chapter enrich 项目文件.json 章节号 [-w 目标字数]
```

每章生成包含：
1. 正文撰写（首章/后续章节提示词）
2. 蓝图合规检查
3. 全局摘要更新
4. 角色状态更新

## 导出

```
python3 -m kakafu_novel export markdown 项目文件.json [-o 输出文件.md]
python3 -m kakafu_novel export text 项目文件.json [-o 输出文件.txt]
```
