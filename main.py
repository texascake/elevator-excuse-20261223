#!/usr/bin/env python3
"""Write the entry line for the make.fun elevator-excuse competition.

The program writes exactly one line of text to /output/entry.txt: the
elevator's own first-person excuse for stopping between floors. The
output path is absolute because the grader may run this program from
any working directory. The asserts guard the competition gate, which
allows only 1-160 characters on a single line, with no quotation marks
wrapping the whole line. The quote-guard assert exists because the
competition rules forbid wrapping the entire entry line in quotation
marks, so it checks the first and last characters are not both quotes.
"""

import os

EXCUSE = (
    "I ding at every floor, open my doors, close my doors, and nobody "
    "has thanked the ding in eleven years, so between 3 and 4 we are "
    "renegotiating."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE
    assert not (EXCUSE.startswith('"') and EXCUSE.endswith('"'))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
