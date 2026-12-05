---
name: example-skill
description: 标准 Skill 结构示例。当用户需要了解如何编写 WorkBuddy/AI Skill、需要 SKILL.md 模板、或需要参考 scripts/references/assets 目录如何组织时，应使用本 Skill。
agent_created: true
---

# Example Skill

## Purpose

演示一个符合 WorkBuddy 规范的标准 Skill 应如何组织：元数据、工作流说明，以及三类可选资源目录。

## When to use

- 需要创建一个新 Skill 但不确定目录结构时
- 需要参考 `SKILL.md` 的 frontmatter 写法时
- 需要了解 `scripts/`、`references/`、`assets/` 的使用场景时

## Workflow

1. 阅读本文件的 frontmatter，确认 `name`、`description`、`agent_created` 三个必需字段。
2. 根据任务需要，决定是否使用 bundled resources：
   - 需要确定性执行的逻辑 → 查阅 `scripts/`
   - 需要领域知识 / schema / 文档 → 查阅 `references/`
   - 需要输出用的模板 / 图片 / 字体 → 查阅 `assets/`
3. 创建新 Skill 时，复制整个 `example-skill/` 目录，替换内容并重命名。

## Bundled Resources

- `scripts/example.py`：示例脚本，演示如何放置可执行代码。
- `references/usage.md`：参考文档，演示如何放置按需加载的知识。
- `assets/.gitkeep`：占位文件，演示资源目录的保留方式。

## Notes

- 正文使用祈使句 / 不定式，面向另一个 AI 实例撰写。
- 保持 SKILL.md 精简（< 5k 词），详细资料放入 `references/`。
- 删除示例中不需要的资源文件和目录。
