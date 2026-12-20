#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM - variant A entry."""

from pathlib import Path

LINE = (
    "Since 2019 I've kept the engagement ring you never gave Mara "
    "in my ice tray. At 2 a.m. I rattle it when Jess gets water."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
