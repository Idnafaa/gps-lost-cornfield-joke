"""GPS joke entry: one line a GPS unit says to a completely lost driver.

The program writes the line to /output/entry.txt. The grader's gate
wants UTF-8 text of 1 to 200 characters on a single line, so the line
is checked here before anything is written.
"""

import os
from pathlib import Path

JOKE = (
    "You have arrived at your destination. Unfortunately, your "
    "destination is a cornfield, and so are you."
)

MAX_CHARS = 200


def resolveOutputDir() -> Path:
    """Return the output directory, preferring MAKEFUN_OUTPUT_DIR,
    then OUTPUT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def build_joke() -> str:
    # Collapse any accidental double spaces from the wrapped literal,
    # so the judged line is exactly one clean sentence chain.
    line = " ".join(JOKE.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"joke must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    return line


def main() -> None:
    line = build_joke()
    out_dir = resolveOutputDir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(f"wrote {len(line)}-char joke to entry.txt")
    print(line)


if __name__ == "__main__":
    main()
