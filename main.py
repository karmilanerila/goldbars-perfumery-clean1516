#!/usr/bin/env python3
"""Night Bus, Window Fogged.

One short DIY perfume recipe inspired by the publicly known notes of
Black Opium: bitter black coffee steam on cold glass, vanilla like a
warm coat. Coffee leads vanilla 4:3 so the blend stays a deep, dark
gourmand instead of turning into a sweet cafe dessert.
"""
import os
from pathlib import Path

ENTRY = """Night Bus, Window Fogged — bitter coffee steam on cold glass, vanilla like a warm coat, not dessert.
50g parfum, 20% concentrate. Weigh on a 0.01g scale:
black coffee CO2 extract 3.20g
vanilla absolute 2.40g
cedarwood oil 1.50g
patchouli oil 0.90g
jasmine absolute 0.70g
orange blossom absolute 0.50g
pear fragrance oil 0.50g
pink pepper oil 0.30g
perfumer's alcohol 40.00g
Warm thick absolutes in your palm so they pour.
1. Stir patchouli, cedar and vanilla in glass until uniform. Add coffee, then jasmine, orange blossom, pear; pink pepper last so the bright top stays alive.
2. Add alcohol in 3 pours, swirling between. Cap and shake 30 seconds.
3. Macerate 14 days dark and cool, shaking daily the first week. Cure 7 more days untouched, filter if cloudy, then bottle.
Coffee leads vanilla 4:3; florals and pear are a cold-air lift, woods dry the finish.
Patch test first: 1 drop on inner elbow, wait 24 hours; do not use if red or itchy. Avoid eyes and broken skin. Flammable.
"""


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


REQUIRED = (
    "coffee", "vanilla", "jasmine", "orange blossom", "pear",
    "pink pepper", "patchouli", "cedar", "macerate", "cure",
    "patch test",
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-1000")
    missing = [term for term in REQUIRED if term not in ENTRY.lower()]
    if missing:
        raise SystemExit(f"entry is missing required parts: {missing}")
    dest = output_path()
    dest.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {dest} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
