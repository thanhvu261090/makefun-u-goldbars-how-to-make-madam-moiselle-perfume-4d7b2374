import os
import sys

# One short "inspired by" recipe (279 chars, 1-280 gate): drop counts in
# perfumer's alcohol, 4-week maceration, patch-test safety note.
# All 14 public notes are named; the commercial formula is proprietary.
ENTRY = "Madam Moiselle: 30ml perfumer's alcohol. Top: orange 6, mandarin 5, bergamot 4, orange blossom 3. Heart: Turkish rose 4, jasmine 4, ylang ylang 3, mimosa 2. Base: patchouli 3, musk 2, vanilla 2, vetiver 2, tonka 1, opoponax 1. Macerate 4 wks; filter. Patch-test; never undiluted."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
sys.stdout.write(ENTRY)
