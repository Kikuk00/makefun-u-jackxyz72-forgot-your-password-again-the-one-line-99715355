"""Forgot Your Password Again: The One-Line Excuse.

Writes exactly one excuse (<= 140 characters) to /output/entry.txt.
Python 3.13, standard library only, deterministic.
"""

from pathlib import Path

# The believable detail: a forced seasonal rotation, Summer2025! ->
# Autumn2025!, done last Tuesday. The joke lands on muscle memory:
# the fingers keep typing the old season at the login screen.
LINE = (
    "IT forced me from Summer2025! to Autumn2025! last Tuesday. "
    "Unfortunately, my fingers still report for duty in July."
)


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert len(LINE) <= 140, f"entry is {len(LINE)} chars, limit is 140"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
