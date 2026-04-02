import questionary
from rich.console import Console
from rich.panel import Panel

from .files import read_primer, write_primer

console = Console()


def run():
    content = read_primer()
    if content is None:
        console.print("[red]No Primer.md found.[/red]")
        return
    console.print(Panel(content, title="Session Primer", border_style="blue"))

    if questionary.confirm("Anything to update before we start?", default=False).ask():
        goal = questionary.text("What's the goal for this session?").ask()
        last = questionary.text("What did you last complete?").ask()
        next_steps = questionary.text("Next steps?").ask()
        blockers = questionary.text("Any blockers?").ask()
        if None in (goal, last, next_steps, blockers):
            raise SystemExit(0)
        write_primer(goal, last, next_steps, blockers)
        console.print("[green]Primer updated.[/green]")
