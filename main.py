"""Entry for the make.fun bounty "Your Session Has Expired: The One-Line Version That Hurts".

The brief: squeeze the dreaded session-expired notice into one funny,
painful sentence. This script sanity-checks that sentence (non-empty,
a single line, 1-199 characters) and drops it into /output/entry.txt
for submission. Standard library only, nothing third-party.
"""

# The sting: the unsaved work doesn't just vanish — it leaves you for someone who saves.

import sys
from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 199

LINE = "Your session has expired. Please log in again — the website remembers you; it just doesn't miss you."


def problems_with(text: str) -> list[str]:
    """Collect every validation problem with the line; empty means it is fine."""
    problems: list[str] = []
    if not text.strip():
        problems.append("line is blank")
    if any(ch in text for ch in ("\n", "\r")):
        problems.append("line must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            f"line is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    return problems


def write_entry(text: str) -> None:
    """Persist the validated line to the submission file."""
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(text, encoding="utf-8")


def run() -> int:
    issues = problems_with(LINE)
    if issues:
        for issue in issues:
            print(f"error: {issue}", file=sys.stderr)
        return 1
    write_entry(LINE)
    print(LINE)
    print(f"({len(LINE)} characters, valid)")
    return 0


if __name__ == "__main__":
    sys.exit(run())
