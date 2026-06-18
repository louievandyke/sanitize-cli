from sanitizer import sanitize_text


def test_private_and_public_classification():
    text = "10.1.1.1 connected to 8.8.8.8"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "<PRIVATE_IP_1> connected to <PUBLIC_IP_1>"


def test_multiple_private_ips_get_distinct_placeholders():
    text = "10.0.0.1 192.168.1.10 8.8.8.8"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "<PRIVATE_IP_1> <PRIVATE_IP_2> <PUBLIC_IP_1>"


def test_ports_preserved():
    text = "10.1.1.1:4647 connected to 10.1.1.2:4647"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "<PRIVATE_IP_1>:4647 connected to <PRIVATE_IP_2>:4647"


def test_cidr_prefix_preserved():
    text = "route 10.0.0.0/16 via gateway"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == "route <PRIVATE_CIDR_1>/16 via gateway"


def test_invalid_ip_left_alone():
    text = "version 999.999.999.999 is not an ip"
    result = sanitize_text(text, profile="infra-safe")
    assert result.text == text


def test_ipv6_classified():
    text = "listening on 2001:4860:4860::8888"
    result = sanitize_text(text, profile="infra-safe")
    assert "<PUBLIC_IP_1>" in result.text
    assert "2001:4860" not in result.text
