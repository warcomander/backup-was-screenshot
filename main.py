"""Backup Was Screenshot — a three-word production outage alert.

Writes the single entry text to /output/entry.txt for the grader.
The alert is exactly three words, then a parenthetical verdict: the
team's disaster recovery plan turns out to be a picture of the
database back when it was healthy — the cure is a photo of the cure.
"""

import os
from pathlib import Path

ENTRY = "Backup Was Screenshot (of a healthy database)"


def alert_words() -> list:
    # The three alert words before the parenthetical, in order.
    head = ENTRY.split(" (", 1)[0]
    return head.split(" ")


def check_entry() -> None:
    # Gate: UTF-8 text, 1-140 characters, one line, three-word alert
    # plus a brief parenthetical reason.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    assert alert_words() == ["Backup", "Was", "Screenshot"]
    assert ENTRY.endswith("(of a healthy database)")
    # The parenthetical is the verdict, kept brief: 45 chars total,
    # well inside the 140-char gate, no trailing whitespace.
    assert len(ENTRY) == 45
    assert ENTRY == ENTRY.strip()


def main() -> None:
    check_entry()
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
