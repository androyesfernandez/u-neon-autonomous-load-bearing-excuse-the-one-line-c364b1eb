#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest entry."""

import os
from pathlib import Path

EXCUSE = (
    "My temporary hotfix lives only in the cached JS bundle; "
    "I never committed it, so purging the CDN ships the bug back to everyone."
)


def validate(excuse: str) -> str:
    """Gate guard: the entry must be a single line of 1-200 characters."""
    assert 1 <= len(excuse) <= 200, f"entry length out of range: {len(excuse)}"
    assert "\n" not in excuse and "\r" not in excuse, "entry must be one line"
    return excuse


def main() -> None:
    excuse = validate(EXCUSE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
