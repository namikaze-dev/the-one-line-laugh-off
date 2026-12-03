#!/usr/bin/env python3
"""make.fun entry: The One-Line Laugh-Off.

Writes one line to /output/entry.txt: one funny line on a free topic.
"""

TEXT = "I opened the fridge for the seventh time tonight, and my smart fridge sighed and ordered pizza for both of us."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
