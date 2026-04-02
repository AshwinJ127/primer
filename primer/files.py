from pathlib import Path

_CONFIG_TEMPLATE = """# {name}

## What this is
{description}

## Stack
{stack}

## Current goal
{goal}
"""

_PRIMER_TEMPLATE = """# Session Primer

## Active goal
{goal}

## Last completed
{last_completed}

## Next steps
{next_steps}

## Blockers
{blockers}
"""


def write_config(agent, project_name, description, stack, goal):
    Path(agent["config_file"]).write_text(
        _CONFIG_TEMPLATE.format(
            name=project_name,
            description=description,
            stack=stack,
            goal=goal,
        ),
        encoding="utf-8"
    )


def write_primer(goal, last_completed="Nothing yet.", next_steps="None.", blockers="None."):
    Path("Primer.md").write_text(
        _PRIMER_TEMPLATE.format(
            goal=goal,
            last_completed=last_completed,
            next_steps=next_steps,
            blockers=blockers,
        ),
        encoding="utf-8"
    )


def read_primer():
    path = Path("Primer.md")
    return path.read_text(encoding="utf-8") if path.exists() else None


def primer_exists():
    return Path("Primer.md").exists()


def config_exists(agent):
    return Path(agent["config_file"]).exists()
