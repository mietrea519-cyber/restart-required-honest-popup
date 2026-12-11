#!/usr/bin/env python3
"""Write the honest restart-required popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required: your 3-hour render is at 99% and nothing's saved, "
    "so we'll restart now — or in 10 minutes mid-presentation. "
    "The update moves the Settings icon 3 pixels left."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
