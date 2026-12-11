#!/usr/bin/env python3
"""Write one 3-ingredient recipe line to /output/entry.txt."""

import os

LINE = (
    "Leeks, cream, Parmesan: char halves cut-side down in a dry pan "
    "till black-edged, braise in cream 15 min, broil Parmesan golden "
    "— smoky, silky, bistro-rich."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
