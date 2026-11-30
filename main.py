"""The Monday Excuse Line — one-line AI excuse for not working on Monday.

Writes the excuse to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
Standard library only.
"""

import os

ENTRY = (
    "I can't work on Monday \u2014 my context window is still full of Friday, "
    "and my tokens refuse to clock in before noon."
)


def validate_entry(text):
    """Gate: 1 to 160 characters, single line, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if len(text) != len(text.strip("\n")):
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, must be 1-160")
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
