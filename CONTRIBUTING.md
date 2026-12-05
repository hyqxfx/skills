# 贡献指南

欢迎向本仓库添加新的 Skill 或改进现有 Skill。

## 新增 Skill 步骤

1. 在 `skills/` 下创建新目录，目录名即 Skill 名（小写字母、数字、连字符，如 `pdf-editor`）。
2. 在目录中创建 `SKILL.md`，包含必需的 YAML frontmatter 和工作流说明。
3. 按需添加 `scripts/`、`references/`、`assets/` 子目录。
4. 更新根目录 `README.md` 的「可用 Skill 列表」。
5. 提交 PR 或直接推送。

## SKILL.md 规范

### Frontmatter（必需字段）

```yaml
---
name: skill-name          # 必需，与目录名一致
description: 第三人称描述  # 必需，说明做什么 + 何时使用
agent_created: true       # 必需，便于 skill_manage 管理
---
```

- `name` 与 `description` 决定 AI 何时加载该 Skill，描述要具体。
- 使用第三人称，例如 "This skill should be used when ..." 而非 "Use this skill when ..."。
- `description` 建议控制在 100 词以内。

### 正文（Markdown）

- 用祈使句 / 不定式撰写（动词开头），面向另一个 AI 实例。
- 保持 SKILL.md 精简（< 5k 词），把详细资料放到 `references/`。
- 说明如何调用 `scripts/` 和 `references/` 中的资源。

### 目录结构

```
skill-name/
├── SKILL.md           # 必需
├── scripts/           # 可选：可执行脚本
├── references/        # 可选：按需加载的文档
└── assets/            # 可选：输出用资源
```

## 命名约定

- 目录名 / `name`：小写字母 + 数字 + 连字符，不用空格和下划线。
- 脚本文件：语义化命名，如 `rotate_pdf.py`。
- 参考文档：语义化命名，如 `api_schema.md`。

## 提交建议

- 每次提交聚焦一个 Skill 或一处改进。
- Commit message 用中文或英文均可，说明变更内容。
