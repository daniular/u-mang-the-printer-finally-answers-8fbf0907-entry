"""Printer entry: write one line in the printer's voice to /output/entry.txt."""

import os

LINE = "Sheet 41,210 jammed. I fed the other 41,209 flawlessly, so please keep thumping me — it clearly helps."


MAX_CHARS = 240


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
