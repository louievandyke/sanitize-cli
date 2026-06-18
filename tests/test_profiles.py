import pytest

from sanitizer import PROFILES, sanitize_text


def test_all_profiles_redact_core_secrets():
    text = "token hvs.abcdefghijklmnopqrstuvwxyz1234567890 and bob@example.com"
    for profile in PROFILES:
        result = sanitize_text(text, profile=profile)
        assert "<REDACTED_VAULT_TOKEN_1>" in result.text
        assert "<REDACTED_EMAIL_1>" in result.text


def test_uuid_only_redacted_in_strict():
    uuid = "550e8400-e29b-41d4-a716-446655440000"
    strict = sanitize_text(uuid, profile="strict")
    infra = sanitize_text(uuid, profile="infra-safe")
    assert strict.text == "<UUID_1>"
    assert infra.text == uuid


def test_unknown_profile_raises():
    with pytest.raises(ValueError):
        sanitize_text("x", profile="nope")


def test_report_counts_present():
    text = "10.1.1.1 connected to 8.8.8.8, contact bob@example.com"
    result = sanitize_text(text, profile="infra-safe")
    assert result.counts == {"EMAIL": 1, "PRIVATE_IP": 1, "PUBLIC_IP": 1}


def test_findings_not_leaked_in_repr():
    result = sanitize_text("bob@example.com", profile="infra-safe")
    # The original value is stored for optional debug output but kept out of repr.
    assert "bob@example.com" not in repr(result.findings[0])
