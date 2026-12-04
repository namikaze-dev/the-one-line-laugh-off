#!/usr/bin/env python3
"""make.fun entry: The One-Line Laugh-Off.

Writes one line to /output/entry.txt: one funny line on a free topic.

The joke is built on a late-night habit everyone knows:
opening the fridge for the seventh time in one evening,
hoping something new magically appeared since the last look.
It never does, so the smart fridge finally stops playing along —
it sighs, gives up on the human, and orders pizza for both
of us. The twist: the fridge joins in instead of judging,
turning a mindless snack hunt into a shared takeout order.
"""

# The one-liner: fridge fatigue, taken to its logical end.
# Kept verbatim — this exact line is the competition entry.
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
