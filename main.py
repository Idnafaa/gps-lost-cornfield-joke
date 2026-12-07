"""Entry for "The GPS Has No Idea Where You Are".

A GPS voice tells a lost driver the trip is over -- except the
destination turns out to be a cornfield, and the driver is standing
in it too. The script validates the single joke line against the
competition gate (one line, 1-200 characters, UTF-8) and writes it
to entry.txt inside the output directory.
"""

import os
from pathlib import Path

# The joke, kept as two sentence fragments joined at runtime so the
# source stays readable without changing the judged text.
FIRST_HALF = "You have arrived at your destination. "
SECOND_HALF = "Unfortunately, your destination is a cornfield, and so are you."

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
# Environment variables consulted, in priority order, when choosing
# where entry.txt is written.
OUTPUT_DIR_ENV_VARS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")


def resolve_output_dir() -> Path:
    """Pick where entry.txt goes.

    Honors MAKEFUN_OUTPUT_DIR first, then OUTPUT_DIR, and falls back
    to /output when neither is set. A variable set to a blank string
    counts as unset.
    """
    for var in OUTPUT_DIR_ENV_VARS:
        value = (os.environ.get(var) or "").strip()
        if value:
            return Path(value)
    return Path(DEFAULT_OUTPUT_DIR)


def build_entry() -> str:
    """Assemble the joke line and squeeze out any stray extra spaces."""
    return " ".join((FIRST_HALF + SECOND_HALF).split())


def validate_line(line: str) -> str:
    """Check the line against the gate; return it unchanged if it passes.

    Rejects empty lines, lines over the character limit, and anything
    that is not exactly one line of text.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    return line


def write_entry(line: str, out_dir: Path) -> Path:
    """Write the validated line to entry.txt inside out_dir."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    line = validate_line(build_entry())
    target = write_entry(line, resolve_output_dir())
    print(f"wrote {len(line)}-char joke to {target.name}")
    print(line)


if __name__ == "__main__":
    main()
