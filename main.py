"""Cold brew concentrate recipe entry.

Design: every character earns its place. Exact weights (100g coffee,
800g water) plus the 1:8 ratio stated outright, a grind cue a beginner
can see (sea salt), a 12-hour room-temperature steep, paper filtering,
and a 1:1 dilution, which lands the served cup near a balanced 1:16.
The anti-bitterness secret is concrete and plausible: never squeeze
the grounds, because the fine particles forced through carry the
bitter, muddy flavours. Ordered steps, plain words, no adjectives
wasted, and the whole recipe stays inside the 180-character gate.
"""

import os
from pathlib import Path

RECIPE = (
    "100g coarse coffee (sea salt) + 800g cold water (1:8) in jar; "
    "stir, cover, steep 12h room temp. Paper-filter; never squeeze "
    "grounds—fines turn bitter. Dilute 1:1 cold water."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
