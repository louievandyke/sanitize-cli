from sanitizer import sanitize_text


def test_repeated_email_same_placeholder():
    text = "alice@example.com emailed alice@example.com again"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "<REDACTED_EMAIL_1> emailed <REDACTED_EMAIL_1> again"
    assert result.counts["EMAIL"] == 1


def test_distinct_values_distinct_placeholders():
    text = "alice@example.com and bob@example.com"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "<REDACTED_EMAIL_1> and <REDACTED_EMAIL_2>"
    assert result.counts["EMAIL"] == 2


def test_repeated_host_same_placeholder():
    text = (
        "nomad-client-01 connected to server.\n"
        "nomad-client-01 later disconnected."
    )
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == (
        "<HOST_1> connected to server.\n"
        "<HOST_1> later disconnected."
    )


def test_repeated_ip_same_placeholder():
    text = "10.0.0.5 -> 10.0.0.5 -> 8.8.8.8"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "<PRIVATE_IP_1> -> <PRIVATE_IP_1> -> <PUBLIC_IP_1>"
