import questionary

from .agents import agent_names


def run():
    agent_name = questionary.select(
        "Which agent are you using?",
        choices=agent_names(),
    ).ask()
    if agent_name is None:
        raise SystemExit(0)

    project_name = questionary.text("Project name:").ask()
    description = questionary.text("What does it do?").ask()
    stack = questionary.text("Stack / languages:").ask()
    goal = questionary.text("What's your goal for this session?").ask()

    if None in (project_name, description, stack, goal):
        raise SystemExit(0)

    return {
        "agent_name": agent_name,
        "project_name": project_name,
        "description": description,
        "stack": stack,
        "goal": goal,
    }
