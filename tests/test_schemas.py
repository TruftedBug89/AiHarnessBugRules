import json
from pathlib import Path

import pytest
import yaml

from ai_harness_rules.validator import RuleValidator


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(("extension", "serialize"), [("json", json.dumps), ("yaml", yaml.safe_dump)])
def test_rules_schema_accepts_external_files(tmp_path, extension, serialize):
    rules = {
        "rules": [{
            "id": "TEST-001",
            "category": "test",
            "severity": "medium",
            "title": "Sample rule",
            "description": "A schema validation fixture.",
        }],
    }
    rules_file = tmp_path / f"sample.{extension}"
    rules_file.write_text(serialize(rules), encoding="utf-8")

    assert RuleValidator(ROOT / "schemas/rules.schema.json").validate_file(str(rules_file))
