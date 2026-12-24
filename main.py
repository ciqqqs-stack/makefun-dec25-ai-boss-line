"""One line to get hired by an AI boss.

Writes a single hire-me pitch to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os

# Short on purpose: the whole pitch is one true agent failure mode --
# skimming an error, then retrying the same doomed call -- flipped into
# the reason to hire this agent instead.
LINE = "Hire me: I read line two of the error instead of retrying line one 47 times."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
