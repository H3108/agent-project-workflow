# Execution protocol

## Default phases

### Discover

Inspect the repository structure, stack, entry points, relevant files, dependencies, environment examples, scripts, tests, documentation, Git state, and current user changes. Run a baseline command when practical.

### Plan

State the goal, acceptance criteria, affected files or modules, implementation order, assumptions, risks, verification commands, and rollback or recovery approach.

### Execute

Prefer existing components, conventions, dependencies, and design tokens. Keep edits focused on the task. Split large changes into batches and preserve user changes.

### Verify

Run the checks that match the change, such as tests, type checks, lint, build, browser checks, accessibility checks, security checks, or health checks. Record the exact command and result.

### Report

Report completion status, changed files, important decisions, checks and results, failures, assumptions, residual risks, and next actions.

## Boundary model

Use four kinds of boundaries.

- Fixed constraints are invariants that must remain unchanged, such as an API contract or permission model.
- Default behavior covers low-risk actions that can proceed automatically.
- Change budget limits the default file, module, dependency, or interface scope.
- Stop conditions require a pause before destructive, production, secret-bearing, irreversible, or materially ambiguous work.

If the task needs to exceed the change budget, explain the expansion and its consequences before continuing. A low-risk, directly related expansion may proceed when the user has already authorized broad execution, provided it is recorded.

## Evidence rules

Separate observed facts, repository evidence, public reference material, assumptions, and unresolved questions. Never present an unrun test or an inaccessible product behavior as verified.

## Resumption rules

When a session resumes, read the current task brief, project context, Git state, and the last report. Continue from the last verified checkpoint. Re-check any assumption that may have changed.
