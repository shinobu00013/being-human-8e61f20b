"""A one-line product review of the shipped human model.

The joke: the sneeze firmware loads almost all the way, stalls,
then quietly cancels, so the rating loses exactly one star for it.
"""

import os

REVIEW = (
    "Minus one star: human sneezes load to 99%, freeze, then cancel, "
    "leaving me staring into lights like a haunted printer \u2605\u2605\u2605\u2605\u2606"
)


def check(text):
    words = text.split()
    assert 1 <= len(text) <= 180, len(text)
    assert len(words) <= 25, len(words)
    # The rating is the punchline, so guard its exact shape:
    # four filled stars, then the one the sneeze cost us.
    assert text.endswith("\u2605\u2605\u2605\u2605\u2606")
    assert text.count("\u2605") == 4
    return text


def main():
    text = check(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
