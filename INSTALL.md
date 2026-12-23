# Installation

## Codex Skill Installer

安装完整 Skill 包：

```bash
python "$CODEX_HOME/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --url https://github.com/H3108/agent-project-workflow/tree/main/skill/agent-project-workflow
```

如果 `CODEX_HOME` 没有设置，默认路径通常是 `~/.codex`。

## Git clone

适用于需要查看、修改或集成 Prompt pack 的场景：

```bash
git clone https://github.com/H3108/agent-project-workflow.git
```

Skill 的目录是：

```text
skill/agent-project-workflow/
```

## Direct links

- Repository
  https://github.com/H3108/agent-project-workflow
- Complete Skill directory
  https://github.com/H3108/agent-project-workflow/tree/main/skill/agent-project-workflow
- Skill entrypoint
  https://raw.githubusercontent.com/H3108/agent-project-workflow/main/skill/agent-project-workflow/SKILL.md

直接加载原始 `SKILL.md` 适合阅读入口说明。完整执行需要同时加载该目录下的 `references/` 文件。

## Other agent platforms

将 `prompts/` 目录作为项目提示词资源加载，或将 `skill/agent-project-workflow/` 目录映射到目标 Agent 的 Skill 目录。若平台不支持 Skill 目录，可以使用 `prompts/AI_MASTER_PROMPT.md` 作为入口。
