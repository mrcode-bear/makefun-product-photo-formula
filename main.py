"""The Product Photo Prompt Formula.

One fill-in prompt formula for clean product photos, plus one
filled example for a small, specific product. Swap only the
bracketed slots; keep the final quality clause fixed.
Revision note (2026-12-14): comment-only touch-up, entry unchanged.
Approved for submission 2026-12-14; wording left exactly as reviewed.
"""
import os

ENTRY = (
    "FORMULA: '[Product + material/color] on [background/surface], "
    "[lighting], shot at [camera angle] with [lens], [style/mood], "
    "[one prop/context detail], sharp label and texture, true colors, "
    "no hands, clutter, or distortion.' EXAMPLE: 'Matte sage ceramic "
    "mug on wet travertine, soft window light from the left with a "
    "gentle shadow, 45-degree three-quarter angle, 85mm lens, calm "
    "minimalist cafe style, thin steam curl and folded linen napkin "
    "beside it, crisp glaze texture, true colors, no hands, clutter, "
    "or distortion.' Swap only the bracketed slots; keep the last "
    "clause fixed for clean listings."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY + "\n")
print(ENTRY)
