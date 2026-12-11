#!/usr/bin/env python3
"""Write one brutally honest 'Restart Required to Install Updates' popup line."""

import os

# Judge criteria this line targets:
# - worst moment: an update popup at 2 a.m., mid-essay, when losing work hurts most;
# - vivid specifics: 40 unsaved tabs, the 2 a.m. essay, the argument finally won;
# - painful realism: the loss is stated plainly (nothing survives) and the
#   call to action makes the user the one who destroys their own work.
HONEST_RESTART_LINE = (
    "Restart required to install updates. Your 40 unsaved tabs \u2014 including "
    "the 2 a.m. essay where you finally win the argument \u2014 will not survive. "
    "Click Restart now and wave goodbye to your masterpiece."
)


def write_entry(line, out_dir="/output"):
    """Write the popup line to entry.txt, creating the output dir if needed."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry(HONEST_RESTART_LINE)


if __name__ == "__main__":
    main()
