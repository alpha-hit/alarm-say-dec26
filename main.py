#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock.

Writes the chosen entry line (1-160 characters, one line) to entry.txt in
MAKEFUN_OUTPUT_DIR if set, otherwise /output.
"""

import os

ENTRY = "Shh, stop now and I'll get up at 7:10 and tell everyone you're why I'm a morning person, you beautiful little liar."


def write_entry(text=ENTRY):
    assert 1 <= len(text) <= 160, "entry over the character gate"
    assert "\n" not in text, "entry must be one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        return "entry.txt"


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
