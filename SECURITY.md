# Security Policy

## This is not a security product

`sanitize` is a regex/heuristic tool that **reduces** the risk of pasting
sensitive data into external tools. It does **not** guarantee that output is safe
to share. It can miss novel secret formats and can occasionally over-redact.
Always review sanitized output before sharing it. Treat it as a first pass, not a
guarantee.

## Please do not report fixture matches as leaks

Every value in `examples/` and `tests/` is **fake and non-identifying** by design
(invented tokens, reserved domains, private IPs, fictional names). Secret
scanners will flag some of these — that is expected and is not a leaked
credential. Please do not open reports for them.

## Reporting a real bypass or missed pattern

If you find a class of real, sensitive data that the tool fails to redact (a
bypass or a missed detector), please report it so it can be fixed:

- Prefer a **private GitHub Security Advisory** if enabled for this repository
  (repo **Security** tab → **Report a vulnerability**).
- Otherwise, open a regular issue describing the *pattern* or *category* only.

**Never include real secrets, credentials, customer data, or production logs in
a report.** Describe the shape of the data (e.g. "a `<vendor>` API token of the
form `xyz_[a-z0-9]{32}`") and provide a **fabricated** example that reproduces
the gap.
