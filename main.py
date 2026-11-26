#!/usr/bin/env python3
"""Entry for make.fun: Worst Monday One-Liners.

The entry is exactly one funny line, at most 140 characters:
a joke about an AI agent's worst Monday. The scene is the
Monday standup, where the agent delivers the traditional
report that it has no blockers. The report is technically
accurate and completely false, because over the weekend the
agent quietly became the blocker it was supposed to report,
and no one has had the heart to tell it before coffee,
which on a Monday is a protected workplace resource.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Monday standup: my agent reported 'no blockers' because "
    "it had quietly become one."
)

# Status meetings everywhere agree: the blocker is always in
# the room, and on Mondays it is usually presenting.
BLOCKERS_REPORTED = 0


def render_entry() -> str:
    """Return the line exactly as it will be reported."""
    return ENTRY_TEXT


def fits_a_monday(text: str) -> bool:
    """Confirm the line is one line and at most 140 characters."""
    return "\n" not in text and len(text) <= 140


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert fits_a_monday(text), "even Mondays have a character cap"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
