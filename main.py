"""Houseplant review entry: a dropped leaf, framed instead of heard.

Deterministic and standard-library only.
"""

from pathlib import Path

PLANT_VERDICT = "I dropped a leaf as a warning. He framed it. We are no longer communicating in the same language."
OUTPUT_FILE = Path("/output/entry.txt")


def deliver_review() -> None:
    if not 1 <= len(PLANT_VERDICT) <= 199:
        raise ValueError("houseplant review exceeds the 199-character gate")
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(PLANT_VERDICT, encoding="utf-8")


if __name__ == "__main__":
    deliver_review()
