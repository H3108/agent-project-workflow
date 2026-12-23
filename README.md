# agent-project-workflow

[![Validate](https://github.com/H3108/agent-project-workflow/actions/workflows/validate.yml/badge.svg)](https://github.com/H3108/agent-project-workflow/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

`agent-project-workflow` is a reusable execution framework for AI coding agents. It helps an agent understand a repository, define a bounded task, make incremental changes, verify the result, and leave an auditable report.

项目提供两种使用方式。Prompt pack 可以复制到支持文本指令的 AI 编程工具，Codex Skill 可以安装到支持 Skill 的 Agent 环境。

## 适用场景

- 新项目初始化和已有项目接手
- 功能开发、缺陷修复和代码重构
- 企业级 UI 研究、审查和修复
- 安全、依赖、性能和工程审计
- 低风险的无人值守执行
- 跨会话继续执行和阶段性验收

## 工作模型

```text
项目认知 → 任务规划 → 分批实施 → 阶段验证 → 最终报告 → 复盘更新
```

该框架使用四类边界控制执行范围。

- 固定约束，描述不得改变的 API、权限、数据和业务规则
- 默认行为，描述低风险情况下可以自动完成的工作
- 变更预算，限制默认文件、模块、依赖和接口范围
- 暂停条件，覆盖生产环境、密钥、不可逆迁移和重大兼容变化

普通任务可以保持较高自动化程度。涉及数据库、认证、权限、支付、部署、发布或生产环境时，流程会转为分阶段执行，并要求保留验证和恢复信息。

## 仓库结构

```text
prompts/                         可复制的任务模板和执行规则
examples/                        已填写的任务示例
skill/agent-project-workflow/    Codex Skill 包
scripts/                         仓库自检脚本
```

## 快速开始

### 使用 Prompt pack

先读取以下文件。

```text
prompts/AI_MASTER_PROMPT.md
prompts/AI_EXECUTION_RULES.md
prompts/AI_TASK_TEMPLATE.md
```

UI、交互或可访问性任务再读取：

```text
prompts/AI_UI_AUDIT_TEMPLATE.md
```

然后填写 `AI_TASK_TEMPLATE.md` 中的任务目标、约束、验收标准和变更预算。

### 安装 Codex Skill

完整 Skill 目录：

[https://github.com/H3108/agent-project-workflow/tree/main/skill/agent-project-workflow](https://github.com/H3108/agent-project-workflow/tree/main/skill/agent-project-workflow)

Skill 入口文件：

[https://raw.githubusercontent.com/H3108/agent-project-workflow/main/skill/agent-project-workflow/SKILL.md](https://raw.githubusercontent.com/H3108/agent-project-workflow/main/skill/agent-project-workflow/SKILL.md)

推荐使用完整目录安装。只加载 `SKILL.md` 可以查看入口说明，但会缺少 `references/` 下的模式说明。

在支持 Codex Skill Installer 的环境中，可以直接执行：

```bash
python "$CODEX_HOME/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --url https://github.com/H3108/agent-project-workflow/tree/main/skill/agent-project-workflow
```

PowerShell：

```powershell
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$installer = Join-Path $codexHome 'skills/.system/skill-installer/scripts/install-skill-from-github.py'
python $installer --url 'https://github.com/H3108/agent-project-workflow/tree/main/skill/agent-project-workflow'
```

如果已经克隆仓库，也可以使用本地目录安装：

```powershell
$skillRoot = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $HOME '.codex\skills' }
New-Item -ItemType Directory -Force -Path $skillRoot | Out-Null
Copy-Item -Recurse -Force .\skill\agent-project-workflow (Join-Path $skillRoot 'agent-project-workflow')
```

安装后可以显式调用：

```text
$agent-project-workflow
```

示例：

```text
请使用 $agent-project-workflow 处理当前项目。

先读取项目上下文和执行规则，检查 Git 状态并建立基线。然后根据任务范围制定计划，在变更预算内实施，完成适合项目的验证，并汇报修改文件、命令结果、风险和恢复方式。
```

### 在其他 Agent 中使用

将 `prompts/` 作为提示词资源加载，或将 `skill/agent-project-workflow/` 作为 Skill 目录加载。不同 Agent 的发现机制可能不同，Skill 的入口文件和 `references/` 目录结构保持不变即可迁移。

远程仓库地址：

```text
https://github.com/H3108/agent-project-workflow
```

## 任务模式

| 模式 | 适用场景 | 默认行为 |
| --- | --- | --- |
| Discovery | 第一次接手项目 | 只建立项目上下文，不修改业务代码 |
| Plan | 复杂改造或高风险任务 | 输出方案、范围、风险和验证方式 |
| Review and repair | 常规开发和审查 | 检查、修改并验证 |
| Unattended low-risk | 低风险连续修复 | 在变更预算内自动执行，遇到高风险条件暂停 |
| Staged execution | 接口、权限、迁移和部署 | 分阶段执行并保留检查点 |

## 验证

仓库自检不依赖第三方 Python 包。

```bash
python scripts/validate_skill.py
```

GitHub Actions 会在 push 和 pull request 时运行相同检查。

Skill 的详细校验也可以使用 Codex Skill Creator 提供的验证脚本完成。

## 项目集成建议

通用规则放在本仓库，项目事实放在目标项目。推荐在目标项目维护以下文件。

```text
AI_PROJECT_CONTEXT.md
AI_EXECUTION_RULES.md
AI_UI_RULES.md
AI_DECISIONS.md
```

项目专属的技术栈、目录、运行命令、设计规范、API 约定和权限规则不应写进通用 Skill。这样可以减少跨项目污染，也能避免规则过期。

## 版本与兼容性

- 当前版本见 `VERSION`
- 变更记录见 `CHANGELOG.md`
- `main` 分支用于稳定版本
- 规则或 Skill 入口发生变化时，应同步更新版本和变更记录

## 贡献

请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。新增规则时优先提供真实使用场景、可验证的行为和最小范围的修改，避免把单个项目的特殊要求写成通用约束。

## 许可证

本项目采用 [MIT License](LICENSE)。
