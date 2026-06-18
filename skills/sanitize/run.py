#!/usr/bin/env python3
"""Path-safe entry point for the bundled sanitizer.

Lets the skill be invoked from any working directory:

    python3 /path/to/skills/sanitize/run.py input.txt --profile infra-safe --report

It puts this script's own directory on sys.path so the bundled ``sanitizer``
package imports without any install step, then defers to ``sanitizer.cli.main``.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sanitizer.cli import main  # noqa: E402  (import after sys.path tweak)

if __name__ == "__main__":
    raise SystemExit(main())
