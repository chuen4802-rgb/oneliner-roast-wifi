#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal roast of the author's own Wi-Fi to
/output/entry.txt, deterministically, using only the standard library.
"""

import os

LINE = (
    "My Wi-Fi has full bars and zero shame: it drops every call at the "
    "good part, then blames the weather like a boyfriend who swears he "
    "texted back."
)


def main():
    # The gate allows 1 to 180 characters; keep the line inside it.
    assert 1 <= len(LINE) <= 180, "roast must fit the 180-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
