"""The Worst Line an AI Could Say — entry program.

Writes a single pickup line (140 characters or fewer) to /output/entry.txt.
The line is fixed text: a machine that swipes in 0.004 seconds, then stops
itself with a terms-of-service disclaimer.
"""

from pathlib import Path

ENTRY = (
    "I would swipe right on you in 0.004 seconds, but my terms of service "
    "say I must read you this disclaimer first."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
