from pathlib import Path

import pytest

from primer.agents import get_agent
from primer.files import (
    config_exists,
    primer_exists,
    read_primer,
    write_config,
    write_primer,
)


@pytest.fixture(autouse=True)
def use_tmp(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


def test_write_config_creates_file():
    agent = get_agent("Claude Code")
    write_config(agent, "MyProject", "A CLI tool", "Python", "Write the MVP")
    assert Path("CLAUDE.md").exists()


def test_write_config_content():
    agent = get_agent("Claude Code")
    write_config(agent, "MyProject", "A CLI tool", "Python", "Write the MVP")
    text = Path("CLAUDE.md").read_text()
    assert "# MyProject" in text
    assert "A CLI tool" in text
    assert "Python" in text
    assert "Write the MVP" in text


def test_write_config_correct_filename():
    agent = get_agent("Codex")
    write_config(agent, "Foo", "bar", "Go", "ship it")
    assert Path("AGENTS.md").exists()
    assert not Path("CLAUDE.md").exists()


def test_write_primer_creates_file():
    write_primer("Build the thing")
    assert Path("Primer.md").exists()


def test_write_primer_content():
    write_primer("Build the thing", last_completed="Nothing.", next_steps="Start.", blockers="None.")
    text = Path("Primer.md").read_text()
    assert "# Session Primer" in text
    assert "Build the thing" in text
    assert "Nothing." in text


def test_write_primer_defaults():
    write_primer("goal only")
    text = Path("Primer.md").read_text()
    assert "# Session Primer" in text
    assert "goal only" in text
    assert "Nothing yet." in text
    assert "None." in text


def test_read_primer_returns_none_when_missing():
    assert read_primer() is None


def test_read_primer_returns_content():
    write_primer("test goal")
    content = read_primer()
    assert content is not None
    assert "test goal" in content


def test_primer_exists_false():
    assert not primer_exists()


def test_primer_exists_true():
    write_primer("x")
    assert primer_exists()


def test_config_exists_false():
    agent = get_agent("Claude Code")
    assert not config_exists(agent)


def test_config_exists_true():
    agent = get_agent("Claude Code")
    write_config(agent, "P", "d", "s", "g")
    assert config_exists(agent)
