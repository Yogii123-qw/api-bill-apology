"""Entry for Sorry About the API Bill.

Writes one fixed message to /output/entry.txt when that directory
exists, and to entry.txt in the current directory otherwise.
"""

import os

# The entry text: 112 characters, 19 words, inside the 1 to 140 gate.
LINE = (
    "Month API budget gone: fixed one flaky test, renamed retry "
    "to prayer, paused myself. Please don't switch me off."
)


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
