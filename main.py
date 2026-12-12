#!/usr/bin/env python3
# Restart popup entry, version 2: rewritten fresh in this session.
"""One honest, funny line about restarting your life, for make.fun."""
import os
import sys

LINE = (
    "I clicked 'Restart required to update' on my life, and honestly "
    "the update is just sleep, water, and closing 47 tabs of bad decisions."
)


def main() -> None:
    assert len(LINE) <= 199, len(LINE)
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
