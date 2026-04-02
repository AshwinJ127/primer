from pathlib import Path
from unittest.mock import patch

import pytest

from primer.cli import main


@pytest.fixture(autouse=True)
def use_tmp(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


def test_first_run_writes_config_and_primer():
    answers = {
        "agent_name": "Claude Code",
        "project_name": "TestProj",
        "description": "A test project",
        "stack": "Python",
        "goal": "Build it",
    }
    with patch("primer.cli.first_run_wizard", return_value=answers), \
         patch("primer.cli._launch"):
        main()

    assert Path("CLAUDE.md").exists()
    assert Path("Primer.md").exists()
    assert "# TestProj" in Path("CLAUDE.md").read_text()


def test_returning_session_calls_session_run():
    Path("Primer.md").write_text("# Session Primer\n\n## Active goal\nTest\n")
    Path("CLAUDE.md").write_text("# Proj\n")

    with patch("primer.cli.returning_session") as mock_session, \
         patch("primer.cli._launch"):
        main()

    mock_session.assert_called_once()


def test_launch_warns_if_binary_missing():
    answers = {
        "agent_name": "Claude Code",
        "project_name": "P",
        "description": "d",
        "stack": "s",
        "goal": "g",
    }
    with patch("primer.cli.first_run_wizard", return_value=answers), \
         patch("shutil.which", return_value=None), \
         patch("primer.cli.console") as mock_console:
        main()
    output = str(mock_console.print.call_args_list)
    assert "not found" in output


def test_launch_runs_agent_binary(tmp_path):
    answers = {
        "agent_name": "Claude Code",
        "project_name": "P",
        "description": "d",
        "stack": "s",
        "goal": "g",
    }
    with patch("primer.cli.first_run_wizard", return_value=answers), \
         patch("shutil.which", return_value="/usr/local/bin/claude"), \
         patch("subprocess.run") as mock_run:
        main()

    mock_run.assert_called_once_with(["claude"])
