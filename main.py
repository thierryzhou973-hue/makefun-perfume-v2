"""Perfume recipe entry, inspired-by and not a copy.

A 30 ml home blend: bright citrus and lychee over
rose and jasmine, settling into patchouli, vetiver
and soft vanilla musk. Drops are listed in order,
with maceration, patch-test and flame warnings.
"""
import os

BASE = "Inspired-by (not a copy), 30 ml: in a dark spray bottle add 24 ml perfumer's alcohol"
NOTES = "then orange 18 drops, bergamot 14, grapefruit 12, lychee 9, rose 7, jasmine 5, patchouli 7, vetiver 5, vanilla 7, white musk 14."
METHOD = "Shake 30s, rest 4 weeks cool and dark (shake every other day), then 7 days untouched."
SAFETY = "Patch-test first; keep away from flame."
DRY = "Bright citrus-lychee over rose-jasmine, settling into patchouli-vetiver and soft vanilla-musk."
ENTRY = " ".join([BASE + ", " + NOTES, METHOD, SAFETY, DRY])


def write_entry():
    """Write the recipe to entry.txt in the output folder."""
    assert "Patch-test" in ENTRY, "safety note missing"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
