"""Blitzen Granted Amnesty.

Writes Santa's single-line excuse for a delayed Christmas delivery to
entry.txt in the output directory. The line is kept short enough for
the 140-character gate and lands its twist in a single sweep: a
reindeer who found his own name on the naughty list, a runway
sit-in, and the amnesty that finally got the sleigh airborne.
"""

import os

LINE = (
    "Sorry I'm late, dear — Blitzen found himself on the naughty list "
    "and staged a runway sit-in until I granted amnesty."
)


def main() -> None:
    """Write the excuse line to the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
