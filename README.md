# Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/lebahclipper/product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/lebahclipper/product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty **The Product Photo Prompt Formula**: one reusable
fill-in prompt formula plus one filled example that turns any small product into
a studio-quality e-commerce photo.

## Entry text

```text
FORMULA: Studio e-commerce photo of [PRODUCT: colour+material+key detail], hero-centred on [SURFACE], [ANGLE: 45° three-quarter|top-down|straight-on], [LENS: 85mm f/8, tack-sharp label], [LIGHTING: large softbox 45° upper-left, white bounce right, one soft shadow], [BACKGROUND: seamless matte [COLOUR] sweep], [STYLE: premium minimal, true colour, gentle reflection], fills 80% of square frame, no hands/text/logos/clutter.
EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug with speckled glaze, hero-centred on pale oak, 45° three-quarter, 85mm f/8 tack-sharp, large softbox upper-left, white bounce right, one soft shadow, seamless matte warm-cream sweep, premium minimal, true colour, fills 80% of square frame, no hands, text or clutter.
```

752 characters, 98 words — inside the 1–780 character gate and under 120 words.

## Run

```bash
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Deterministic: two runs produce byte-identical output.
