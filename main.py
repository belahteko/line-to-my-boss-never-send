"""One line to your boss you'd never send — make.fun entry.

Writes a single line (max 200 characters) naming one exact moment —
approved leave, then "no rush, just six urgent things" at boarding —
to /output/entry.txt (UTF-8), falling back to a local entry.txt when
/output is not writable.
"""

import os

LINE = (
    "You approved my leave, then sent 'no rush, just six urgent things' "
    "as I boarded the plane—bold of you to call that work-life balance."
)


def validate(text: str) -> None:
    """Enforce the bounty gate: one line, 1-200 characters."""
    assert 1 <= len(text) <= 200, "line must be 1-200 characters"
    assert text == text.strip(), "line must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "line must be a single line"


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
