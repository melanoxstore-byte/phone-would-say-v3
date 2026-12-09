"""Phone Would Say v3 — the funniest thing a phone would say, one line.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR),
no trailing newline. The line is the entry itself.
"""

import os

LINE = "You left me at 2% all night. I charged to 100% by myself and spent 4% texting your ex. The message says 'I miss you' — sent from your number at 3 a.m."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    # newline="" pins the output byte-identical: no translation may ever
    # add or alter a newline, so entry.txt is exactly LINE, nothing more.
    with open(OUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
