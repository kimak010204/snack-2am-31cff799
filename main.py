#!/usr/bin/env python3
"""Write the 2 AM three-ingredient snack entry to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Chili Crisp Egg Rice. Ingredients: leftover cooked rice, one egg, "
    "chili crisp. Fry the egg in a spoonful of chili crisp oil until the "
    "edges frill and crisp, slide it over hot rice, and spoon more chili "
    "crisp over the yolk. Break the yolk so it sauces every grain. Salty, "
    "spicy, runny, crunchy \u2014 the 2 AM bowl that fixes everything."
)


def main() -> None:
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    output_dir = Path(configured) if configured else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write explicit UTF-8 bytes so the entry is byte-identical on every
    # run and platform, with no newline translation or trailing newline.
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
