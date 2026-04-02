import shutil
import subprocess

from rich.console import Console

from .agents import AGENTS, get_agent
from .files import config_exists, primer_exists, write_config, write_primer
from .session import run as returning_session
from .wizard import run as first_run_wizard

console = Console()


def main():
    if primer_exists():
        agent = _detect_agent()
        returning_session()
    else:
        console.print("[bold]Welcome to primer.[/bold] Let's set up your session.\n")
        answers = first_run_wizard()
        agent = get_agent(answers["agent_name"])
        write_config(agent, answers["project_name"], answers["description"], answers["stack"], answers["goal"])
        write_primer(answers["goal"])

    _launch(agent)


def _detect_agent():
    for a in AGENTS:
        if config_exists(a):
            return a
    import questionary
    from .agents import agent_names
    name = questionary.select("Which agent?", choices=agent_names()).ask()
    if name is None:
        raise SystemExit(0)
    return get_agent(name)


def _launch(agent):
    cmd = agent["command"]
    if not shutil.which(cmd):
        console.print(f"[yellow]Warning: '{cmd}' not found on PATH. Files written but agent not launched.[/yellow]")
        return
    console.print(f"\n[green]Launching {agent['name']}...[/green]\n")
    subprocess.run([cmd])
