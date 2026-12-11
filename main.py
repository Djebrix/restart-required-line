#!/usr/bin/env python3
"""Write one brutally honest 'Restart Required to Install Updates' popup line."""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs \u2014 including "
    "the 2 a.m. essay where you finally win the argument \u2014 will not survive. "
    "Click Restart now and wave goodbye to your masterpiece."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
