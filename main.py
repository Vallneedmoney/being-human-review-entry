"""Entry for make.fun's 'Funniest One-Line Review of Being Human Wins'.

Writes the one-line review to /output/entry.txt (UTF-8, no trailing newline).
The star rating closes the sentence, as the brief requires.
"""

import os

ENTRY = (
    "Being human: my brain deletes why I entered the kitchen in 4 seconds, "
    "then replays my 2009 typo at 3 a.m. in 4K: ★★☆☆☆"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
