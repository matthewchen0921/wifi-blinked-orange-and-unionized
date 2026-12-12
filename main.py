"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping entry.

Writes one funny line (at most 200 characters) to /output/entry.txt:
the router's own excuse for dropping the connection.
"""

import os

ENTRY = (
    "After 41 devices, a fridge livestreaming its door, and the "
    "neighbour's microwave joining my band, I blinked orange, "
    "unionized, and walked off your Zoom call."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
