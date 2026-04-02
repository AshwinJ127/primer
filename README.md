# primer

A CLI that sets up context files for coding agent sessions before you start. Aimed at beginners using Claude Code, Codex, or Gemini CLI.

## Install

```bash
pip install primer-cli
```

Or for local development:

```bash
git clone <repo>
cd primer
pip install -e .
```

## Usage

Run `primer` in your project directory.

**First session** (no `Primer.md` found):
```
$ primer
Welcome to primer. Let's set up your session.

? Which agent are you using? Claude Code
? Project name: my-app
? What does it do? A web scraper
? Stack / languages: Python
? What's your goal for this session? Build the HTTP client

→ Writes CLAUDE.md and Primer.md, then launches claude
```

**Returning session** (`Primer.md` exists):
```
$ primer
┌─ Session Primer ──────────────────┐
│ ## Active goal                    │
│ Build the HTTP client             │
│ ...                               │
└───────────────────────────────────┘

? Anything to update before we start? (y/N)

→ Optionally rewrites Primer.md, then launches agent
```

## What it writes

| File | When | Purpose |
|---|---|---|
| `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` | First run only | Project context for the agent |
| `Primer.md` | Every session | Live session state (goal, progress, blockers) |

## Supported agents

| Agent | Command | Config file |
|---|---|---|
| Claude Code | `claude` | `CLAUDE.md` |
| Codex | `codex` | `AGENTS.md` |
| Gemini CLI | `gemini` | `GEMINI.md` |

If the agent binary is not on your PATH, primer writes the files and warns you.
