from primer.agents import AGENTS, agent_names, get_agent


def test_agent_count():
    assert len(AGENTS) == 3


def test_agent_names():
    names = agent_names()
    assert names == ["Claude Code", "Codex", "Gemini CLI"]


def test_get_agent_found():
    agent = get_agent("Claude Code")
    assert agent["command"] == "claude"
    assert agent["config_file"] == "CLAUDE.md"


def test_get_agent_codex():
    agent = get_agent("Codex")
    assert agent["command"] == "codex"
    assert agent["config_file"] == "AGENTS.md"


def test_get_agent_gemini():
    agent = get_agent("Gemini CLI")
    assert agent["command"] == "gemini"
    assert agent["config_file"] == "GEMINI.md"


def test_get_agent_missing():
    assert get_agent("Cursor") is None
