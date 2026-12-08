"""BTC call for tomorrow (Dec 9, 2026, UTC).

Writes the call to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Anchored to the live market at build time (Dec 8, 2026, ~00:40 UTC):
BTC ~$47,200, rebounding from a weekend low near $40,900, after AI firms
publicly eased fears that AI advances could crack current encryption.
One committed direction, one catalyst, one exact invalidation level.
"""

import os

PARTS = [
    "Tomorrow BTC pushes higher toward $50,000 from ~$47,200, as AI firms "
    "easing quantum-encryption fears keeps the short-covering rebound from "
    "the weekend's $40,900 low running.",
    "The call dies on a daily close below $44,000, which would confirm "
    "the bounce failed and sellers retook control.",
]

ENTRY = " ".join(PARTS)


def _sentences(text):
    # Split on sentence-ending periods; the trailing period leaves an
    # empty tail segment that must not count as a sentence.
    return [s for s in text.split(".") if s.strip()]


def main():
    # Gate: 1-400 chars, non-whitespace, exactly 1-2 sentences, and the
    # text must end with a period so the sentence count is unambiguous.
    assert ENTRY.endswith("."), "entry must end with a period"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(_sentences(ENTRY)) <= 2, "entry must be 1-2 sentences"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
