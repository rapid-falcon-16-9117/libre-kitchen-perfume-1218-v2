#!/usr/bin/env python3
"""Kitchen-table perfume entry writer (Libre-inspired, original recipe).

Emits the final recipe text as entry.txt in the directory named by
MAKEFUN_OUTPUT_DIR, falling back to /output when that variable is unset.
"""

import os
from pathlib import Path

RECIPE = (
    "Inspired-by Libre (original, not proprietary), one 50.0g bottle at 20% "
    "fragrance = eau de parfum strength, expect 6-8h wear, moderate sillage. "
    "Top: lavender 1.2g, mandarin 1.1g, blackcurrant 0.6g, petitgrain 0.5g. "
    "Heart: lavender 0.8g, orange blossom 1.7g, jasmine 1.1g. "
    "Base: musk 1.5g, vanilla 0.9g, cedar 0.4g, ambergris 0.2g. "
    "Carrier: perfumer's alcohol 40.0g. Sum: 3.4+3.6+3.0+40.0=50.0g. "
    "Method on 0.1g scale: weigh base, heart, top into clean glass\u2014heaviest "
    "first so volatiles evaporate last; add alcohol, cap, shake 30s. "
    "Macerate dark cupboard 14 days, shake daily\u2014darkness slows oxidation "
    "of citrus/lavender; rest 2 days. Label date; if lavender shouts, next "
    "batch move 0.3g heart lavender to musk. Safety: patch-test inner elbow, "
    "wait 24h; stop if itchy/red, keep from eyes/flame."
)


# Ingredient weights in grams, grouped by layer, for the self-check below.
LAYER_GRAMS = {
    "top": (1.2, 1.1, 0.6, 0.5),
    "heart": (0.8, 1.7, 1.1),
    "base": (1.5, 0.9, 0.4, 0.2),
    "carrier": (40.0,),
}
CHAR_LIMIT = 800
EXPECTED_TOTAL_G = 50.0


def self_check(text: str) -> None:
    """Fail loudly if the entry breaks the gate or the weights drift."""
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {CHAR_LIMIT}")
    total = sum(sum(weights) for weights in LAYER_GRAMS.values())
    if abs(total - EXPECTED_TOTAL_G) > 1e-9:
        raise ValueError(f"ingredients sum to {total}g, expected {EXPECTED_TOTAL_G}g")
    fragrance = total - sum(LAYER_GRAMS["carrier"])
    concentration = fragrance / total
    if abs(concentration - 0.20) > 1e-9:
        raise ValueError(f"fragrance share is {concentration:.0%}, expected 20%")


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(chosen)


def main() -> None:
    self_check(RECIPE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(RECIPE, encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {entry_path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
