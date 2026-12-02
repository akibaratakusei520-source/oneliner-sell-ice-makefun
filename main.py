"""Sell Ice to a Penguin in One Line — a one-line entry for make.fun.

The pitch reframes the product entirely: it is not ice, it is a
limited-edition glacier, pre-chilled by nature and delivered by a bird
who knows cold better than the customer does.
"""

import os
from pathlib import Path

LINE = "It's not ice, it's a limited-edition glacier, pre-chilled by nature and delivered by a bird who knows cold better than you do."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
