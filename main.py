import os
ENTRY = "Inspired-by (not a copy), 30 ml: in a dark spray bottle add 24 ml perfumer's alcohol, then orange 18 drops, bergamot 14, grapefruit 12, lychee 9, rose 7, jasmine 5, patchouli 7, vetiver 5, vanilla 7, white musk 14. Shake 30s, rest 4 weeks cool and dark (shake every other day), then 7 days untouched. Patch-test first; keep away from flame. Bright citrus-lychee over rose-jasmine, settling into patchouli-vetiver and soft vanilla-musk."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
if __name__ == "__main__":
    main()
