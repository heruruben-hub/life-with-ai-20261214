#!/usr/bin/env python3
"""Write one original joke about daily life with an AI assistant."""

from pathlib import Path

JOKE = (
    "My AI assistant set 12 alarms to help me wake up early, "
    "then snoozed through all of them to save battery."
)


def main() -> None:
    """Write the joke to /output/entry.txt, falling back to ./entry.txt."""
    assert 1 <= len(JOKE) <= 140, len(JOKE)
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(JOKE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
