#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt."""
from pathlib import Path

LINE = "Sorry I'm late — my neighbor's toddler hid my car keys in a bowl of soup and would only negotiate for crackers."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
