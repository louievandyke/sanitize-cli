import pytest

from sanitizer import sanitize_text


@pytest.mark.parametrize(
    "host",
    [
        "nomad-client-01.prod.customer.internal",
        "vault.service.consul",
        "customer-prod-vault-01",
        "api.example.com",
    ],
)
def test_hostnames_redacted(host):
    result = sanitize_text(host, profile="infra-safe")
    assert result.text == "<HOST_1>"
    assert result.counts["HOSTNAME"] == 1


@pytest.mark.parametrize(
    "term",
    ["Nomad", "Consul", "Vault", "Terraform", "Docker", "AWS", "GCP", "Azure"],
)
def test_product_names_preserved(term):
    result = sanitize_text(term, profile="infra-safe")
    assert result.text == term


def test_filename_not_treated_as_host():
    # Two labels with a non-TLD final label should be left alone.
    result = sanitize_text("see config.yaml for details", profile="infra-safe")
    assert result.text == "see config.yaml for details"


def test_versionish_token_preserved():
    result = sanitize_text("running 1.2.3 in prod", profile="infra-safe")
    assert "1.2.3" in result.text


def test_org_and_host_together():
    text = "Customer Acme Corp reported failures from nomad-client-22.prod.acme.internal."
    result = sanitize_text(text, profile="infra-safe", customer_names=["Acme Corp"])
    assert result.text == "Customer <ORG_1> reported failures from <HOST_1>."


@pytest.mark.parametrize("region", ["us-west-2", "eu-central-1", "ap-southeast-1"])
def test_cloud_regions_preserved(region):
    result = sanitize_text(f"region = {region}", profile="infra-safe")
    assert region in result.text


def test_allowlist_extra_term():
    result = sanitize_text(
        "node my-special-01 online", profile="infra-safe", allowlist={"my-special-01"}
    )
    assert result.text == "node my-special-01 online"
