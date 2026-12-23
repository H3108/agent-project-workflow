---
name: agent-project-workflow
description: "Use when an AI agent needs to understand a software project, plan and execute a bounded change, audit a UI or codebase, verify results, or continue work safely across sessions."
---

# Agent Project Workflow

Use this skill to turn an open-ended project request into a traceable execution workflow. It is suitable for new projects, inherited projects, feature work, refactoring, UI review, audits, and bounded unattended execution.

## Operating model

1. Discover the repository, current state, conventions, commands, and relevant documentation.
2. Classify the task as discovery, planning, implementation, UI audit, engineering audit, or verification.
3. Establish a baseline before changing code when the environment allows it.
4. State the scope, acceptance criteria, change budget, assumptions, and stop conditions.
5. Execute in small reversible batches and verify each meaningful batch.
6. Report changed files, commands and results, unresolved risks, and recovery information.

Read [references/execution-protocol.md](references/execution-protocol.md) for the default protocol and boundary rules.

## Context handling

Look for project-level instructions and context files in the repository, including `AGENTS.md`, `CLAUDE.md`, `README.md`, design documents, architecture decisions, and any `AI_*` workflow files. Treat verified repository facts as higher priority than assumptions in a generic template.

If the project context is missing or stale, perform a context discovery pass before making broad changes. Read [references/context-discovery.md](references/context-discovery.md) when this is the first task in a project or the project changed materially.

## Mode routing

- For a small, clearly scoped edit, use the core protocol and keep discovery proportional.
- For a UI or interaction request, read [references/ui-audit.md](references/ui-audit.md).
- For a security, dependency, data, performance, or architecture review, read [references/engineering-audit.md](references/engineering-audit.md).
- For prompt generation or a reusable task brief, read [references/prompt-contract.md](references/prompt-contract.md).

Do not load every reference for every task. Keep the work within the user's requested project and authorization. Do not silently expand the scope, change production systems, expose secrets, perform irreversible migrations, or claim checks that were not run.
