"""The 2 AM Fridge Excuse.

One funny line, spoken by the fridge itself, saved to
/output/entry.txt for the judge. The fridge tried to protect
the snacks from its owner's 2 a.m. self, panicked, and ate
the evidence.
"""

import os

# The excuse in one breath: a noble hiding plan, a moment of
# panic, and the evidence gone. Fifteen words, in the fridge's
# own guilty voice, every word earning its place.
LINE = (
    "I hid your snacks from your 2 AM self, "
    "then panicked and ate the evidence."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert len(LINE.split()) <= 15, LINE.split()
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
