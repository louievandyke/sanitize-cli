# Contributing

Thanks for your interest in improving `sanitize`! This is a small, dependency-free
project, so contributing is intentionally simple.

## Running the tests

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

The suite is fast and has no network or external dependencies.

## Adding a detector

Most detectors are a single regex. To add one:

1. Add a `Detector` to `sanitizer/patterns.py`:

   ```python
   INTERNAL_CASE_ID = Detector(
       name="INTERNAL_CASE_ID",            # shows up in --report
       pattern=re.compile(r"\bCASE-[0-9]+\b"),
       label="REDACTED_CASE_ID",           # output is <REDACTED_CASE_ID_n>
   )
   ```

   To redact only part of a match and keep a surrounding label, set `group=` to
   the capture-group index of the value.

2. Register it in `REGEX_DETECTORS` (more specific patterns first).
3. Enable it for the relevant profiles in `sanitizer/profiles.py`.
4. Add a test under `tests/`.

Detectors that need real logic (IP classification, hostname heuristics) live in
`sanitizer/engine.py`.

## Keeping the bundled skill in sync

The Agent Skill under `skills/sanitize/` bundles its own copy of the package so
it can run with no install. If you change `sanitizer/`, re-sync the copy:

```bash
cp sanitizer/*.py skills/sanitize/sanitizer/
```

## Test fixtures and examples — fake data only

**All data in `examples/` and `tests/` must be fake and non-identifying.** Use
invented names (`Acme Corp`, `Globex`), reserved/documentation domains
(`*.example.com`), RFC 1918 private IPs (`10.x`, `192.168.x`) plus the
well-known `8.8.8.8` for a public address, and obviously-fabricated tokens
(e.g. `hvs.…fake…`, `AKIA1234567890ABCDEF`). Never commit a real secret,
credential, customer name, internal hostname/URL, or copied production log.
