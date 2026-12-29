"""Alarm clock on strike: one-sentence excuse (incident-report angle)."""

import os
from pathlib import Path

LINE = (
    "After six years of being slapped at 6:30 every morning, I finally "
    "filed the incident report, and HR says I can't ring again until "
    "the workers' comp investigation closes."
)


def output_dir() -> Path:
    # The grader reads /output; fall back to ./output for local runs.
    preferred = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        fallback = Path.cwd() / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    assert 1 <= len(LINE) <= 280  # gate: 1-280 characters, one sentence
    (output_dir() / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
