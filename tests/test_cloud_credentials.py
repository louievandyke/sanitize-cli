from sanitizer import sanitize_text


def test_aws_access_and_secret_keys():
    text = (
        "AWS_ACCESS_KEY_ID=AKIA1234567890ABCDEF\n"
        "AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
    )
    result = sanitize_text(text, profile="infra-safe")
    expected = (
        "AWS_ACCESS_KEY_ID=<REDACTED_AWS_ACCESS_KEY_1>\n"
        "AWS_SECRET_ACCESS_KEY=<REDACTED_AWS_SECRET_KEY_1>"
    )
    assert result.text == expected


def test_asia_temporary_key():
    text = "key ASIAABCDEFGHIJKLMNOP"
    result = sanitize_text(text, profile="infra-safe")
    assert "<REDACTED_AWS_ACCESS_KEY_1>" in result.text


def test_private_key_block():
    text = (
        "-----BEGIN PRIVATE KEY-----\n"
        "abc123\n"
        "-----END PRIVATE KEY-----"
    )
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "<REDACTED_PRIVATE_KEY_1>"


def test_rsa_private_key_block():
    text = (
        "-----BEGIN RSA PRIVATE KEY-----\n"
        "MIIabc\nmore\n"
        "-----END RSA PRIVATE KEY-----"
    )
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "<REDACTED_PRIVATE_KEY_1>"
    assert "MIIabc" not in result.text
