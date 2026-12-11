#!/usr/bin/env python3
"""Write one 3-ingredient recipe line to /output/entry.txt."""

import os

LINE = (
    "Leeks, cream, Parmesan: char halved leeks cut-side down till "
    "black-edged, braise in cream 15 minutes, broil Parmesan golden "
    "— silky, smoky, Paris-bistro rich."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
