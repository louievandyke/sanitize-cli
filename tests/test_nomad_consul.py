"""Tests for the HashiCorp Nomad/Consul-specific detectors."""

from sanitizer import sanitize_text


def test_nomad_token_env_var():
    text = "NOMAD_TOKEN=4e1f2a3b-secret-token-value-0001"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "NOMAD_TOKEN=<REDACTED_ACL_TOKEN_1>"


def test_consul_http_token_assignment():
    text = 'CONSUL_HTTP_TOKEN: "b7c9e1d2-aaaa-bbbb-cccc-1234567890ab"'
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == 'CONSUL_HTTP_TOKEN: "<REDACTED_ACL_TOKEN_1>"'


def test_gossip_encryption_key():
    # 32-byte base64 gossip key (fake).
    text = 'encrypt = "cg8e6FzA0bT0Yx1pXmQ2Rk7vNw9sLd3JhUe5oCfBaI="'
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == 'encrypt = "<REDACTED_GOSSIP_KEY_1>"'


def test_gossip_key_boolean_not_redacted():
    text = "encrypt = true"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "encrypt = true"


def test_alloc_and_node_ids_readable_and_correlated():
    text = (
        "client.alloc_runner: alloc_id=8f3c1a2b-1111-2222-3333-444455556666 "
        "on node_id=8f3c1a2b\n"
        "retry alloc_id=8f3c1a2b-1111-2222-3333-444455556666"
    )
    result = sanitize_text(text, profile="infra-safe")
    # Same alloc id reuses one placeholder; node id is its own type.
    assert "<ALLOC_ID_1>" in result.text
    assert "<NODE_ID_1>" in result.text
    assert result.text.count("<ALLOC_ID_1>") == 2
    # The unrelated component name "alloc_runner" is left intact.
    assert "client.alloc_runner" in result.text


def test_eval_and_deployment_ids():
    text = (
        "eval_id=aaaaaaaa-0000-0000-0000-000000000001 "
        "deployment_id=bbbbbbbb-0000-0000-0000-000000000002"
    )
    result = sanitize_text(text, profile="infra-safe")
    assert "eval_id=<EVAL_ID_1>" in result.text
    assert "deployment_id=<DEPLOYMENT_ID_1>" in result.text


def test_resource_ids_active_in_case_summary():
    text = "node_id=8f3c1a2b"
    result = sanitize_text(text, profile="case-summary")
    assert result.text == "node_id=<NODE_ID_1>"


def test_consul_acl_token_block():
    text = (
        "tokens {\n"
        '  agent   = "b7c9e1d2-aaaa-bbbb-cccc-1234567890ab"\n'
        '  default = "4e1f2a3b-0000-1111-2222-333344445555"\n'
        "}"
    )
    result = sanitize_text(text, profile="infra-safe")
    assert 'agent   = "<REDACTED_ACL_TOKEN_1>"' in result.text
    assert 'default = "<REDACTED_ACL_TOKEN_2>"' in result.text


def test_acl_role_keyword_requires_uuid_value():
    # The ACL token detector keys on role names but only fires on a UUID-shaped
    # value, so config words like these are never treated as tokens.
    text = (
        'default_policy = "deny"\n'
        'down_policy = "extend-cache"\n'
        'default = "extend-cache"'
    )
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == text
    assert "REDACTED_ACL_TOKEN" not in result.text


def test_resource_id_keeps_type_over_generic_uuid_in_strict():
    text = "alloc_id=8f3c1a2b-1111-2222-3333-444455556666"
    result = sanitize_text(text, profile="strict")
    # Labeled as ALLOC_ID, not the generic UUID placeholder.
    assert result.text == "alloc_id=<ALLOC_ID_1>"
    assert "UUID" not in result.text
