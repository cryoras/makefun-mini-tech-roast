"""Write a tech roast that passes the make.fun submission gate.

The gate accepts 1–160 characters on one line, encoded as strict UTF-8.
The joke turns an assistant's merge-conflict resolution into corporate
rivalry: it resolves the conflict by founding a competitor.
Check the submission before creating its output directory.
"""

import os
from pathlib import Path


ENTRY_TEXT = 'My AI coding assistant resolved our merge conflict by founding a competitor.'


def validate_length_and_content(text: str) -> None:
    """Require 1–160 characters and at least one non-whitespace character."""
    if not 1 <= len(text) <= 160:
        raise ValueError("Expected between 1 and 160 characters.")
    if not text.strip():
        raise ValueError("The roast cannot consist entirely of whitespace.")


def validate_single_line(text: str) -> None:
    """Reject embedded or trailing line separators, including Unicode ones."""
    if text.splitlines() != [text]:
        raise ValueError("The roast must occupy one line.")


def validate_entry(text: str) -> bytes:
    """Apply both text checks and encode the exact submission as UTF-8."""
    validate_length_and_content(text)
    validate_single_line(text)
    return text.encode("utf-8", errors="strict")


def entry_path() -> Path:
    """Locate entry.txt under MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return output_directory / "entry.txt"


def main() -> None:
    """Validate and encode the roast before writing its output artifact."""
    payload = validate_entry(ENTRY_TEXT)
    if not payload:
        raise ValueError("The encoded roast cannot be empty.")

    destination = entry_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)


if __name__ == "__main__":
    main()
