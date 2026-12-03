"""The Easiest Bounty in the World — exactly one word: the smell of rain on dry earth."""

import os

ENTRY = "Petrichor"


def run():
    text = ENTRY.strip()
    assert len(text.split()) == 1 and text.isalpha(), "entry must be exactly one word, got %r" % text
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
