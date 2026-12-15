#!/usr/bin/env python3
# Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe
# built only from its public notes, sized so a first-timer can weigh
# every oil on a kitchen scale: 10.0 g of oils in 40.0 g of alcohol.

import os as _os
import sys as _sys

_LINES = [
    "La Vie Est Belle-inspired kitchen perfume (50.0 g, 20% oils)",
    "You need a 0.1 g scale, clean 50 ml spray bottle and",
    "fragrance oils named for each note.",
    "Weigh oils into the bottle, taring between each:",
    "base - praline 1.5 g, vanilla 1.0 g, patchouli 0.5 g, tonka bean 1.0 g;",
    "heart - iris 1.5 g, jasmine 1.5 g, orange blossom 1.0 g;",
    "top - blackcurrant 1.0 g, pear 1.0 g (10.0 g oils in all).",
    "Add 40.0 g perfumer's alcohol (95% ethanol), cap, and shake",
    "30 seconds until clear. Macerate 14 days in a dark cupboard,",
    "shaking daily for a week, then rest 2 days before",
    "spraying; the praline-vanilla base softens as the top settles.",
    "Label it with the mixing date and keep it away from heat.",
    "Patch test: dab a drop inside your elbow, wait 24 hours,",
    "and do not wear it if skin itches, burns or reddens.",
]
ENTRY = "\n".join(_LINES)
LIMIT = 800
NOTES = [
    "blackcurrant", "pear", "iris", "jasmine", "orange blossom",
    "praline", "vanilla", "patchouli", "tonka bean",
]
OIL_GRAMS = [1.5, 1.0, 0.5, 1.0, 1.5, 1.5, 1.0, 1.0, 1.0]


def _destination():
    folder = _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return _os.path.join(folder, "entry.txt")


def _check(text):
    assert text.strip(), "blank entry"
    assert 1 <= len(text) <= LIMIT, "outside the character limit"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, "missing public note: " + note
    assert abs(sum(OIL_GRAMS) - 10.0) < 1e-9, "oils must total 10.0 g"
    assert "patch test" in lowered.splitlines()[-2], "end on patch test"


def run():
    _check(ENTRY)
    target = _destination()
    _os.makedirs(_os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(target, "r", encoding="utf-8") as fh:
        assert fh.read() == ENTRY + "\n", "written text changed"
    print(ENTRY)
    return 0


if __name__ == "__main__":
    _sys.exit(run())
