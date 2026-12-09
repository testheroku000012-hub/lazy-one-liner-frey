"""Lazy one-liner entry: writes a single joke line to the grader output."""

import os

LINE = (
    "I spent four hours building a spreadsheet ranking 40 excuses by effort, "
    "color-coded the top ten, and laminated the winner, "
    "all to avoid a two-minute chore."
)


def joke_line() -> str:
    """Return the one-line joke, guaranteed single-line and within the cap."""
    line = " ".join(LINE.split())
    if len(line) > 200:
        raise ValueError(f"line is {len(line)} characters, over the 200 cap")
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(joke_line() + "\n")


if __name__ == "__main__":
    main()
