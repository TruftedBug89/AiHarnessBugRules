from pathlib import Path
import sys
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import preflight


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
