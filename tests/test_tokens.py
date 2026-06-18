from sanitizer import sanitize_text


def test_vault_token_redacted():
    text = "vault token hvs.abcdefghijklmnopqrstuvwxyz1234567890"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "vault token <REDACTED_VAULT_TOKEN_1>"
    assert result.counts["VAULT_TOKEN"] == 1


def test_legacy_vault_token():
    text = "old token s.abcdefghijklmnopqrstuvwxyz123"
    result = sanitize_text(text, profile="infra-safe")
    assert "<REDACTED_VAULT_TOKEN_1>" in result.text


def test_jwt_redacted():
    jwt = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NSJ9.s5c3tSignaturePart00"
    result = sanitize_text(f"auth: {jwt}", profile="infra-safe")
    assert "<REDACTED_JWT_1>" in result.text
    assert jwt not in result.text


def test_bearer_token_keeps_keyword():
    text = "Authorization: Bearer abcdefghijklmnopqrstuvwxyz123456"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "Authorization: Bearer <REDACTED_BEARER_TOKEN_1>"


def test_github_token():
    text = "token=ghp_abcdefghijklmnopqrstuvwxyz0123456789"
    result = sanitize_text(text, profile="infra-safe")
    assert "<REDACTED_GITHUB_TOKEN_1>" in result.text


def test_generic_password_assignment():
    text = 'password = "hunter2supersecret"'
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == 'password = "<REDACTED_SECRET_1>"'


def test_existing_placeholder_not_double_redacted():
    text = 'token = "hvs.abcdefghijklmnopqrstuvwxyz1234567890"'
    result = sanitize_text(text, profile="infra-safe")
    # The vault token detector wins; the generic-secret pass must not clobber it.
    assert result.text == 'token = "<REDACTED_VAULT_TOKEN_1>"'
