"""Friday 5 p.m. hotfix: the sharpest one-line git commit message, a free make.fun entry.

The line this program writes:

    fix: the bug only reproduces on Fridays after 5 p.m., which legally makes it a Monday problem

Written in real commit style — a conventional-commit prefix, a
present-tense summary — and carrying the whole tragedy of the
Friday deploy in one line: the bug is real, it is timed, and by the
laws of every engineering team that ever lived, it now belongs to
Monday.

Writes the line to /output/entry.txt (or ./output/entry.txt outside
the grader), creating the directory when needed.
"""

import os

LINE = "fix: the bug only reproduces on Fridays after 5 p.m., which legally makes it a Monday problem"


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {out} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
