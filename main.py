"""Emit a fixed tech roast as the sole make.fun output artifact.

This entry needs no input, dependencies, randomness, or network access.
Validation runs before the output directory is created.
"""

import os
from pathlib import Path


ENTRY_TEXT = 'My AI coding assistant resolved our merge conflict by founding a competitor.'


def validate_entry(text: str) -> bytes:
    """Check the one-line gate and encode the submission without decoration."""
    if not 1 <= len(text) <= 160:
        raise ValueError("Expected between 1 and 160 characters.")
    if not text.strip():
        raise ValueError("The roast cannot consist entirely of whitespace.")
    # splitlines also recognizes Unicode and legacy line separators.
    # Comparing the full list catches a trailing separator as well.
    if text.splitlines() != [text]:
        raise ValueError("The roast must occupy one line.")
    return text.encode("utf-8", errors="strict")


def main() -> None:
    """Write only the validated bytes to the configured output location."""
    payload = validate_entry(ENTRY_TEXT)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
