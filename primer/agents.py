AGENTS = [
    {"name": "Claude Code", "command": "claude", "config_file": "CLAUDE.md"},
    {"name": "Codex",       "command": "codex",  "config_file": "AGENTS.md"},
    {"name": "Gemini CLI",  "command": "gemini", "config_file": "GEMINI.md"},
]


def agent_names():
    return [a["name"] for a in AGENTS]


def get_agent(name):
    for agent in AGENTS:
        if agent["name"] == name:
            return agent
    return None
