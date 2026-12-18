"""Write one excuse for a forgotten meeting to /output/entry.txt.

The bounty asks for a single English sentence of at most 20 words that an
employee could actually say to their boss, judged on humour, originality and
natural delivery, with a hard gate of 1 to 150 characters.

Construction: a specific time (9:40) anchors the scene, the rehearsal in the
speaker's head escalates into winning the argument with the boss, and the
deadpan final beat reframes the absence as a meeting that already happened.
The apology up front keeps it sayable to a real boss: 18 words, 108
characters, one sentence.
"""

import os

LINE = (
    "Sorry, I rehearsed this meeting at 9:40, won my argument with you "
    "there, and honestly thought we'd finished."
)

MAX_WORDS = 20
MAX_CHARS = 150
OUTPUT_PATH = "/output/entry.txt"


def check_line(line: str) -> None:
    """Assert the line obeys every published limit before it is written."""
    assert line == line.strip(), "no leading or trailing whitespace"
    assert "\n" not in line, "exactly one line"
    assert 1 <= len(line) <= MAX_CHARS, f"gate is 1-{MAX_CHARS} characters"
    words = line.split()
    assert 1 <= len(words) <= MAX_WORDS, f"at most {MAX_WORDS} words"
    # A single sentence: one terminal full stop and no other sentence marks.
    assert line.endswith("."), "ends with a full stop"
    assert line.count(".") == 1, "one sentence, so one full stop"
    assert "!" not in line and "?" not in line, "no extra sentence marks"
    assert line.isascii(), "plain English text"


def main() -> None:
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
