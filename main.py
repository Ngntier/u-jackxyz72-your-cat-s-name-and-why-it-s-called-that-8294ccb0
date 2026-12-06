"""Write the cat-name entry line to entry.txt.

The entry is one line of plain text: the cat's name and the real,
specific reason behind it. The grader reads MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "Our cat is Doorknob \u2014 as a kitten she curled up asleep in the "
    "round sun-patch on the back door, exactly the size and shape of "
    "the brass knob, and she still naps in that spot every afternoon."
)


def main() -> None:
    # Gate: the entry must be one line of 1-280 characters.
    line = LINE.strip()
    if not 1 <= len(line) <= 280 or "\n" in line:
        raise ValueError("entry line must be a single line of 1-280 chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
