# AGENTS.md — Navigation map for AI agents

> This file is the **entry point** for any agent working in this
> repository. It is NOT a rule bible: it is a **map**. Read only what you
> need when you need it (progressive disclosure).

---

## 1. Before starting (mandatory)

1. **Validate your environment**: Run the `init()` tool. If it fails, do not touch the code; report the error and stop.
2. **Check the status**: Read `.memoria/ESTADO_GLOBAL.md` to understand where the last session left off.
3. **Look for work**: Use `get_pending()` to see available tasks in the backlog.

## 2. Repository map

| File / folder            | What it contains                                          | When to read it |
|------------------------------|-----------------------------------------------------------|---------------|
| `backlog.json`               | List of tasks (USE TOOLS TO MODIFY)                       | Read-only for context |
| `.memoria/ESTADO_GLOBAL.md`  | Current session state                                     | Always, when starting |
| `.memoria/historico.jsonl`   | Append-only log of previous sessions                      | If you need historical context |
| `docs/`                      | Architecture, conventions, and verification               | Before implementing / verifying |
| `.opencode/tools/`           | Custom tools definition                                   | To understand what you can do |
## 3. Project Architecture

This project uses **Hexagonal Architecture (Ports and Adapters)**. All details are in `docs/arquitectura.md`


## 4. Agent Choreography (Mandatory TDD)

> ⚠️ **FUNDAMENTAL RULE**: Tests are written BEFORE the code. The user must approve the tests before the `@coder` begins implementing.

| Agent | Role | Access |
|--------|-----|--------|
| `@orchestrator` | Directs and coordinates everything. Creates features, designs plans, runs tests | All |
| `@tester` | Writes tests according to Plan A | Only `tests/` |
| `@coder` | Implements code according to Plan B (with tests) | Only `app/` |
| `@reviewer` | Audits correctness and quality | `app/`, `tests/`, report |

## 5. Project Tools

| Tool | Parameters | Purpose |
|-------------|------------|-----------|
| `init()` | None | Validates Python and the existence of critical files. |
| `get_pending()` | None | Lists all features with a `pending` status. |
| `add_feature()` | `name`, `title`, `description`, `acceptance` (array) | Creates a new task with an auto-incremental ID. |
| `backlog()` | `id`, `status` | Changes the status of an existing task. |
| `check()` | None | Validates Python syntax and runs tests with pytest (MANDATORY). |
| `historico()` | `id`, `tarea`, `detalle`, `archivo`, `estado` | Saves the immutable log of your progress. |

## 6. Feature State Flow

```
pending → in_progress → tests_pendientes → tests_en_revision
       → tests_aprobados → coding → review → done
```

## 7. If you get stuck

- Reread the relevant section of `docs/`.
- If the tool does not do what you expect, **do not invent a workaround**: document the blocker in `.memoria/ESTADO_GLOBAL.md` and stop the session.