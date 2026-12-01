#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes a single fortune-cookie line of wisdom for a person living
in 2026 to /output/entry.txt.
"""

import os

LINE = ("Beware Monday: your trusted deploy fails at 6am; "
        "the fix deletes your best line.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
