import pytest

from sanitizer import sanitize_text
from sanitizer.config import (
    ConfigError,
    config_from_dict,
    find_config,
    load_config,
    parse_minimal_yaml,
)

SAMPLE = """\
# a comment
customer_names:
  - Acme Corp
  - "Globex, Inc."

allowlist:
  - my-special-01

extra_patterns:
  - name: INTERNAL_CASE_ID
    regex: "CASE-[0-9]+"
    label: CASE_ID
  - name: TICKET
    regex: "TCK-[0-9]+"
"""


def test_parse_minimal_yaml_structure():
    data = parse_minimal_yaml(SAMPLE)
    assert data["customer_names"] == ["Acme Corp", "Globex, Inc."]
    assert data["allowlist"] == ["my-special-01"]
    assert data["extra_patterns"][0] == {
        "name": "INTERNAL_CASE_ID",
        "regex": "CASE-[0-9]+",
        "label": "CASE_ID",
    }
    assert data["extra_patterns"][1] == {"name": "TICKET", "regex": "TCK-[0-9]+"}


def test_config_from_dict_builds_detectors():
    cfg = config_from_dict(parse_minimal_yaml(SAMPLE))
    assert cfg.customer_names == ["Acme Corp", "Globex, Inc."]
    assert cfg.allowlist == ["my-special-01"]
    labels = {d.name: d.label for d in cfg.extra_detectors}
    assert labels == {"INTERNAL_CASE_ID": "CASE_ID", "TICKET": "REDACTED_TICKET"}


def test_load_config_and_sanitize(tmp_path):
    (tmp_path / ".sanitizer.yml").write_text(SAMPLE)
    cfg = load_config(tmp_path / ".sanitizer.yml")
    result = sanitize_text(
        "Acme Corp opened CASE-42 and TCK-7 about my-special-01",
        profile="infra-safe",
        customer_names=cfg.customer_names,
        allowlist=set(cfg.allowlist),
        extra_detectors=cfg.extra_detectors,
    )
    assert result.text == "<ORG_1> opened <CASE_ID_1> and <REDACTED_TICKET_1> about my-special-01"


def test_find_config_searches_parents(tmp_path):
    (tmp_path / ".sanitizer.yml").write_text("customer_names:\n  - X\n")
    nested = tmp_path / "a" / "b"
    nested.mkdir(parents=True)
    found = find_config(nested)
    assert found == tmp_path / ".sanitizer.yml"


def test_find_config_missing(tmp_path):
    assert find_config(tmp_path) is None


def test_unknown_key_rejected():
    with pytest.raises(ConfigError):
        config_from_dict({"bogus": []})


def test_bad_regex_rejected():
    with pytest.raises(ConfigError):
        config_from_dict({"extra_patterns": [{"name": "BAD", "regex": "([unclosed"}]})


def test_extra_pattern_requires_name_and_regex():
    with pytest.raises(ConfigError):
        config_from_dict({"extra_patterns": [{"name": "NO_REGEX"}]})
