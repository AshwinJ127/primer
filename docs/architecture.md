# Architecture

## Overview

`primer` is a modular Python package. Each file has one responsibility. Dependencies flow inward — `cli.py` knows about everything; leaf modules (`agents.py`, `files.py`) know about nothing else.

```
cli.py
├── wizard.py      (first-run questions)
├── session.py     (returning session display + updates)
├── files.py       (read/write Primer.md and agent config files)
└── agents.py      (static agent registry)
```

## Modules

### `agents.py`

Static registry of supported coding agents. Each agent is a dict:

```python
{"name": "Claude Code", "command": "claude", "config_file": "CLAUDE.md"}
```

Exports: `AGENTS`, `agent_names()`, `get_agent(name)`.

Adding a new agent means adding one entry here — no other files change.

### `files.py`

All disk I/O. Writes and reads files in the **user's current working directory** (their project), not in the primer package itself.

- `write_config(agent, ...)` — writes `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` once on first run
- `write_primer(goal, ...)` — writes/rewrites `Primer.md`
- `read_primer()` — returns content or None
- `primer_exists()`, `config_exists(agent)` — state checks used by `cli.py` for routing

### `wizard.py`

First-run interactive flow using `questionary`. Asks 5 questions and returns a plain dict. No file I/O — hands results back to `cli.py`.

### `session.py`

Returning-session flow. Reads `Primer.md`, displays it in a `rich` Panel, and optionally asks for updates before rewriting.

### `cli.py`

Entry point. Detects state (`primer_exists()`), routes to wizard or session, then launches the agent binary via `subprocess.run`.

`_detect_agent()` scans existing config files to identify which agent the project uses. Falls back to an interactive prompt if none are found.

`_launch(agent)` checks that the binary exists on PATH before running it. Warns and exits cleanly if not found.

## Data flow

### First run

```
main()
  → first_run_wizard()      # returns {agent_name, project_name, ...}
  → get_agent(agent_name)   # returns agent dict
  → write_config(agent, ...)  # writes CLAUDE.md (or AGENTS.md, GEMINI.md)
  → write_primer(goal)        # writes Primer.md
  → _launch(agent)            # subprocess.run(["claude"])
```

### Returning session

```
main()
  → _detect_agent()         # reads existing config files to identify agent
  → returning_session()     # shows Primer.md panel, optionally rewrites it
  → _launch(agent)          # subprocess.run(["claude"])
```

## File formats

**Agent config file** (written once, not modified after):

```markdown
# Project Name

## What this is
Description

## Stack
Python, FastAPI

## Current goal
Build the auth layer
```

**Primer.md** (rewritten each returning session):

```markdown
# Session Primer

## Active goal
Build the auth layer

## Last completed
Set up the database schema

## Next steps
Write the JWT middleware

## Blockers
None.
```
