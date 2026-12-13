"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt, as the program/v1 harness requires. The joke
flips the classic office lunch-theft complaint: this coworker
leaves the fridge alone and quietly consumes something bigger.
"""

import os

# Revised for punch: the em dash sets up the turn, and the comma
# lets "one bullet at a time" land as the final beat.
LINE = (
    "My AI coworker never steals my lunch from the fridge — "
    "it just eats my job description, one bullet at a time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
