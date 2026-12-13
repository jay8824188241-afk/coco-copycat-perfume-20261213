#!/usr/bin/env python3
"""Emit a beginner DIY inspired-by perfume recipe.

The blend is assembled in olfactory layers (base, heart, top) so the
recipe text itself mirrors how the scent unfolds on skin.
"""
import sys
from pathlib import Path

GATE_LIMIT = 800

LAYERS = [
    ("Parisian Citrus-Rose Roller (inspired-by, not the original)", None),
    ("Makes 10 ml. Need: 10 ml roller bottle, 8 ml perfumer's alcohol "
     "(or high-proof vodka), funnel, essential/fragrance oils.", None),
    ("Base: 4 drops patchouli, 2 vetiver, 3 vanilla, 4 white musk.", "base"),
    ("Heart: 5 drops May rose, 4 jasmine, 3 lychee fragrance oil.", "heart"),
    ("Top: 6 drops bergamot, 5 sweet (Sicilian-style) orange.", "top"),
]

STEPS = [
    "1. Add base oils; swirl 10 seconds to anchor the dry-down.",
    "2. Add heart, then top; swirl. Citrus last keeps it bright.",
    "3. Fill with alcohol to shoulder, cap, roll gently 20 times.",
    "4. Rest in a dark drawer 48 hours, shaking daily; no long maceration.",
    "5. Patch-test on inner elbow; use 1-2 rolls on wrists/neck.",
    "Twist: lychee bridges rose and citrus—sparkling opening, floral heart, "
    "warm musky finish. Keep from heat/flame; stop if irritated.",
]


def build_entry() -> str:
    lines = [text for text, _layer in LAYERS] + STEPS
    return "\n".join(lines)


def gate_check(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > GATE_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, gate is {GATE_LIMIT}")
    # Sanity: every public note family must be named.
    for note in ("orange", "bergamot", "rose", "jasmine", "lychee",
                 "patchouli", "vetiver", "vanilla", "white musk"):
        if note not in text.lower():
            raise ValueError(f"missing note: {note}")


def main(argv: list[str]) -> int:
    entry = build_entry()
    gate_check(entry)
    dest = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(entry, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
