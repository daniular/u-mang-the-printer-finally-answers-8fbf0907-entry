"""Printer entry: write one line in the printer's voice to /output/entry.txt.

The joke: the printer has fed 41,209 sheets flawlessly and jammed exactly
once, on sheet 41,210 — so it argues, with perfect logic, that being
thumped clearly helps and should continue.
"""

import os

SHEETS_FED = 41209
JAMMED_SHEET = 41210

LINE = (
    f"Sheet {JAMMED_SHEET:,} jammed. "
    f"I fed the other {SHEETS_FED:,} flawlessly, "
    "so please keep thumping me — it clearly helps."
)


MAX_CHARS = 240


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
