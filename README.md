# hyqxfx/skills

个人 WorkBuddy / AI Skill 定义库 —— 存放可被 AI 助手加载的技能包（Skill），按标准结构组织，便于复用、分享与版本管理。

## 什么是 Skill

Skill 是模块化的自包含能力包，通过 `SKILL.md` 告诉 AI 助手在特定场景下如何完成任务。每个 Skill 包含：

- `SKILL.md`（必需）：YAML frontmatter 元数据 + Markdown 工作流说明
- `scripts/`（可选）：可执行脚本（Python / Bash 等），用于确定性任务
- `references/`（可选）：按需加载的参考文档、schema、API 说明
- `assets/`（可选）：输出时使用的模板、图片、字体等资源

## 仓库结构

```
skills/
├── README.md              # 本文件
├── CONTRIBUTING.md        # 贡献与新增 Skill 指南
├── .gitignore
└── skills/
    ├── example-skill/     # 示例 Skill，可直接复制改造
    ├── markdown-exporter/ # Markdown → DOCX/PPTX/PDF 等格式转换
    └── markdown-toolkit/  # 目录生成、格式转换、格式修复等
```

## 如何使用

### 方式一：作为项目级 Skill 使用

将本仓库中的某个 Skill 目录复制到目标项目的 `.workbuddy/skills/` 下：

```bash
cp -r skills/example-skill /path/to/your-project/.workbuddy/skills/
```

### 方式二：作为用户级 Skill 使用

复制到用户级目录，跨所有项目可用：

```bash
cp -r skills/example-skill ~/.workbuddy/skills/
```

## 可用 Skill 列表

| Skill | 说明 | 路径 |
|-------|------|------|
| example-skill | 标准 Skill 结构示例，演示 frontmatter、脚本、参考文档的写法 | `skills/example-skill/` |
| markdown-exporter | 将 Markdown 文本转换为 DOCX、PPTX、XLSX、PDF、PNG、HTML、IPYNB、MD、CSV、JSON、JSONL、XML，并提取代码块为独立文件。依赖 CLI：`pip install md-exporter` | `skills/markdown-exporter/` |
| markdown-toolkit | Markdown 瑞士军刀：目录生成（代码块感知）、MD↔HTML 转换、格式修复、HTML 剥离、文件合并、YAML frontmatter 校验、孤儿链接查找。YAML 校验需 `pip install pyyaml` | `skills/markdown-toolkit/` |

## SKILL.md 最小示例

```markdown
---
name: my-skill
description: 用第三人称描述这个 Skill 做什么、何时使用。例如：This skill should be used when users ask about ...
agent_created: true
---

# My Skill

## Purpose
说明这个 Skill 的目的。

## When to use
说明触发场景。

## Workflow
1. 步骤一
2. 步骤二
```

> 注意：`agent_created: true` 是必需的，否则 `skill_manage` 无法修改或删除该 Skill。

## 相关资源

- Skill 创建规范：WorkBuddy 内置 `skill-creator` Skill
- 本仓库贡献指南：[CONTRIBUTING.md](./CONTRIBUTING.md)
