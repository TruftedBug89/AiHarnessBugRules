from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import preflight
import refresh


def test_redaction(tmp_path, capsys):
    sample = tmp_path / "sample.py"
    sample.write_text("x = 0\napi_key = 'dummy-example'\na@example.invalid\n")
    assert preflight.main(["scan", str(sample)]) == 1
    out = capsys.readouterr().out
    assert '[2,"assignment"]' in out and '[3,"email"]' in out
    assert all(value not in out for value in ("dummy", "example", "sample.py", str(tmp_path)))


@pytest.mark.parametrize("name", [".env", "auth.json", "sessions/x.md", "chat.md",
                                  "credentials.py", "history.py", "a/../a.py", "test.key"])
def test_rejected_before_io(name):
    with patch.object(Path, "lstat", side_effect=AssertionError):
        assert preflight.main(["scan", name]) == 2


def test_limits(tmp_path):
    sample = tmp_path / "file.js"
    sample.write_bytes(b"x" * (preflight.LIMIT + 1))
    assert preflight.main(["scan", str(sample)]) == 2
    sample.write_bytes(b"\0")
    assert preflight.main(["scan", str(sample)]) == 2
    sample.write_bytes(b"const x = 1")
    assert preflight.main(["scan", str(sample)]) == 0
    with patch.object(Path, "open", side_effect=AssertionError):
        assert preflight.inspect(tmp_path)["source"] == 1


def test_refresh_local_only(tmp_path, monkeypatch):
    source, client = tmp_path / "source", tmp_path / "client"

    def run(folder, *args):
        subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                        "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false",
                        *args], cwd=folder, check=True, capture_output=True)

    def publish(name, content):
        (source / name).write_text(content)
        run(source, "add", name)
        run(source, "commit", "-m", "fixture")

    run(tmp_path, "init", "-b", "main", "source")
    publish("guide.md", "one")
    run(tmp_path, "clone", "source", "client")
    monkeypatch.setattr(refresh, "ROOT", client)
    assert refresh.refresh(False) == "current"
    publish("guide.md", "two")
    assert refresh.refresh(False) == "different"
    assert (client / "guide.md").read_text() == "one"
    assert refresh.refresh(True) == "updated"
    assert (client / "guide.md").read_text() == "two"
    run(source, "mv", "guide.md", "new.md")
    run(source, "commit", "-m", "rename fixture")
    assert refresh.refresh(True) == "review-changes"
    (client / "guide.md").write_text("local")
    assert refresh.refresh(True) == "local-edits"
    assert (client / "guide.md").read_text() == "local"


def test_failure_redacted(capsys):
    with patch.object(refresh, "git", side_effect=OSError("private detail")):
        assert refresh.main([]) == 1
        assert capsys.readouterr().out == "check-failed\n"
