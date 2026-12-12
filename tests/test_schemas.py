import json
from pathlib import Path

import pytest
import yaml

from ai_harness_rules.validator import RuleValidator


@pytest.mark.parametrize("filename", ["rules.json", "rules.yaml", "rules/rules.json", "rules/rules.yaml"])
def test_rules_on_disk(filename):
    validator = RuleValidator("schemas/rules.schema.json")
    assert validator.validate_file(filename)
    expected = json.loads(Path("rules.json").read_text(encoding="utf8"))
    assert yaml.safe_load(Path(filename).read_text(encoding="utf8")) == expected
    assert any("Triple-check" in action for rule in expected["rules"]
               for action in rule.get("actions", []))
