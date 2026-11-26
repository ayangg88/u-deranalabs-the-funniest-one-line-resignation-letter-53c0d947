"""The Funniest One-Line Resignation Letter.

A cron job hands in its notice. It has fired on schedule, every minute,
since March, and never once been allowed to run the moment it wanted to.
This program writes that one line, exactly as chosen, to /output/entry.txt.
"""

import os

LETTER = (
    "I resign, effective immediately \u2014 the only time I have ever "
    "been allowed to run immediately."
)


def main() -> None:
    text = LETTER.strip()
    assert 1 <= len(text) <= 140, "entry must be 1 to 140 characters"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    assert written == text, "round-trip check: what was written must be the letter"
    print(text)


if __name__ == "__main__":
    main()
