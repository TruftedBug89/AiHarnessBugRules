from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_agents_rules_fit_line_budget():
    lines = (ROOT / "AGENTS.md").read_text(encoding="utf-8").splitlines()
    assert 0 < len(lines) <= 200


def test_claude_imports_canonical_rules():
    assert (ROOT / "CLAUDE.md").read_text(encoding="utf-8") == "@AGENTS.md\n"
