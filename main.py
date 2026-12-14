"""Write the product-photo prompt formula entry (deterministic, no input)."""

import os
from pathlib import Path

# Every photographic decision is a named slot a seller swaps in 1-2 words:
# product, surface, angle, lens, lighting, background and style.
TEMPLATE = (
    "FORMULA: Studio e-commerce photo of [PRODUCT: colour+material+key detail], "
    "hero-centred on [SURFACE], [ANGLE: 45° three-quarter|top-down|straight-on], "
    "[LENS: 85mm f/8, tack-sharp label], [LIGHTING: large softbox 45° upper-left, "
    "white bounce right, one soft shadow], [BACKGROUND: seamless matte [COLOUR] sweep], "
    "[STYLE: premium minimal, true colour, gentle reflection], fills 80% of square "
    "frame, no hands/text/logos/clutter."
)

# Same slots resolved for one specific small product, exactly as shot.
EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug with speckled glaze, "
    "hero-centred on pale oak, 45° three-quarter, 85mm f/8 tack-sharp, large softbox "
    "upper-left, white bounce right, one soft shadow, seamless matte warm-cream sweep, "
    "premium minimal, true colour, fills 80% of square frame, no hands, text or clutter."
)

def build_entry() -> str:
    """Join formula and example, enforcing the gate before anything ships."""
    entry = TEMPLATE + "\n" + EXAMPLE
    # Sealed gate: 1-780 UTF-8 characters; brief: under 120 words in all.
    assert 1 <= len(entry) <= 780, len(entry)
    assert len(entry.split()) < 120, len(entry.split())
    return entry


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
