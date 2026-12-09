#!/usr/bin/env python3
"""Entry for make.fun: "Small Refactor, 214 Files, One Line".

Writes a single commit-message line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Stdlib only, fully deterministic: identical output on
every run.
"""

import os
import stat

LINE = "small refactor: 214 files, zero functional changes, tests pass \u2014 ship it, nothing to see here"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()
