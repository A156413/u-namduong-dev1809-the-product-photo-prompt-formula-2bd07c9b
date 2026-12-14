"""The Product Photo Prompt Formula entry.

Writes one reusable fill-in product-photo prompt formula plus a filled
example to /output/entry.txt. Gate: 1-780 UTF-8 characters; brief: under
120 words, every photographic decision locked as a slot.
"""

import os

MAX_CHARS = 780
MAX_WORDS = 120

ENTRY = """FORMULA: Studio e-commerce photo of [PRODUCT: material+color+one detail], centered on [SURFACE], seamless [BACKGROUND] backdrop, [ANGLE: 45° three-quarter/straight-on/top-down], [LENS: 85mm] at f/[APERTURE], [LIGHTING: softbox key left, white fill right], [SHADOW: soft drop/floating], [PROP: one scale cue or none], crisp label, true colors, no text/hands/clutter, 4:5 crop, product fills 80% of frame.
EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, speckled glaze, centered on pale oak, seamless warm-cream backdrop, 45° three-quarter, 85mm at f/8, softbox key left, white fill right, soft drop shadow, one eucalyptus sprig for scale, crisp glaze, true colors, no text/hands/clutter, 4:5 crop, mug fills 80% of frame."""


def main() -> None:
    # Fail loudly rather than submit an over-limit entry.
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert len(ENTRY.split()) < MAX_WORDS, f"entry is {len(ENTRY.split())} words, limit {MAX_WORDS}"
    for slot in ("[PRODUCT", "[SURFACE]", "[BACKGROUND]", "[ANGLE", "[LENS", "[LIGHTING", "[SHADOW", "[PROP"):
        assert slot in ENTRY, f"missing slot {slot}"
    assert "EXAMPLE:" in ENTRY, "missing filled example"
    # The example must demonstrate the formula, not just repeat its slots.
    assert ENTRY.count("[") == 9, "formula should expose exactly nine fill-in slots"
    assert ENTRY.split("EXAMPLE:", 1)[1].strip(), "filled example must not be empty"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
