"""Write one last-cookie excuse to the entry file.

The excuse comes first, the turn second: Santa's own note made
it official seasonal work, and quality control is no joke.
"""

import os

EXCUSE = "I ate the last Christmas cookie because Santa left a note saying 'quality control,' "
DUTY = "and I take seasonal work seriously."
# 119 characters: inside the 120 cap.
LINE = EXCUSE + DUTY


def main() -> None:
    """Write the single line, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
