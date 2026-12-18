"""One Line: The Fridge at Midnight.

Writes a single funny sentence about opening the fridge at midnight
to /output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = (
    "At midnight I opened the fridge and found only condiments, which is "
    "how I learned my life has plenty of flavor enhancers and nothing "
    "to put them on."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must be 1..280 characters"
    assert LINE.strip(), "line must be non-empty"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
