#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun bounty entry.

Writes the single submission line to the entry file, guarded by the
bounty length gate and verified after writing.
"""

from pathlib import Path

# The exact submission line (104 chars). Do not change a single character.
ENTRY_LINE = "This ice is 10,000 years old, hand-carved, and - unlike your neighbours - it never melts under pressure."

# Bounty length gate: the line must be between 1 and 199 characters.
MIN_LENGTH = 1
MAX_LENGTH = 199

# Where the entry is written, with explicit UTF-8 encoding.
OUTPUT_PATH = Path("/output/entry.txt")


def validate_line(line: str) -> None:
    """Check the entry line against the bounty length gate.

    Raises:
        ValueError: If the line is empty or exceeds the 199-char limit.
    """
    length = len(line)
    if length < MIN_LENGTH:
        raise ValueError(
            f"entry line is empty (length {length}); "
            f"the gate requires {MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    if length > MAX_LENGTH:
        raise ValueError(
            f"entry line is {length} characters, exceeding the "
            f"{MAX_LENGTH}-character limit by {length - MAX_LENGTH}"
        )


def write_entry(line: str, path: Path = OUTPUT_PATH) -> None:
    """Write the line to ``path`` as UTF-8, then verify the round trip.

    Raises:
        RuntimeError: If the file content does not match the line exactly.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != line:
        raise RuntimeError(
            "verify-after-write failed: "
            f"{path} contains {len(written)} characters, "
            f"expected the {len(line)}-character entry line exactly"
        )


def main() -> None:
    """Validate, write, and verify the bounty entry line."""
    validate_line(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    print(f"Wrote {len(ENTRY_LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
