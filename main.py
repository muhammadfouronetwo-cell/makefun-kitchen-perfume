# Entry for make.fun bounty u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.
# Brief: one short DIY perfume recipe inspired by Bleu de Chanel, in grams,
# from the public note list, with mixing/maceration steps and a patch-test note.
import os

ENTRY = (
    "Blue Hour (20g, inspired by Bleu de Chanel): lemon 1.2g, grapefruit 1.0g, "
    "mint 0.3g, ginger 0.5g, cedarwood 1.5g, sandalwood 1.2g, incense 0.3g, "
    "perfumer's alcohol 14g. Add incense, sandalwood and cedarwood to the alcohol "
    "first, swirl, then ginger, mint, grapefruit and lemon. Seal in a dark glass "
    "bottle, shake daily, macerate 14 days cool and dark, then rest 2 days before "
    "first spray. Safety: patch-test on inner elbow and wait 24h; keep citrus "
    "blend off sun-exposed skin."
)

MAX_CHARS = 800
OUTPUT_PATH = "/output/entry.txt"
REQUIRED = ("g,", "macerate", "patch-test")


def validate(entry):
    """Gate: UTF-8 text, 1..800 characters, one line, brief elements present."""
    assert entry == entry.strip() and entry, "entry must be non-empty, unpadded"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert "  " not in entry, "no double spaces"
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    for required in REQUIRED:
        assert required in entry, f"missing brief element: {required}"
    entry.encode("utf-8")
    return entry


def main():
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {OUTPUT_PATH} ({len(text)}/{MAX_CHARS} chars): {text}")


if __name__ == "__main__":
    main()
