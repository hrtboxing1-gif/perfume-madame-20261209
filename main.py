#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun text bounty entry.

Writes a short DIY inspired-by recipe for Madam Moiselle perfume to
/output/entry.txt, covering all 14 public notes with drop proportions,
maceration steps and a safety note, and self-checks the bounty gate
(1-280 characters, not only whitespace) before writing.
"""

import os
import sys

RECIPE = (
    "Madam Moiselle dupe: 30ml alcohol. Top bergamot 10, orange 8, "
    "mandarin 6, orange blossom 4; heart Turkish rose 6, jasmine 5, "
    "ylang ylang 4, mimosa 3; base patchouli 4, white musk 3, vanilla 3, "
    "vetiver 2, tonka 2, opoponax 2. Macerate 4wk dark glass; patch-test, "
    "never neat."
)

# The 14 public notes, in the order the bounty lists them.
TOP_NOTES = ["bergamot", "orange", "mandarin", "orange blossom"]
HEART_NOTES = ["Turkish rose", "jasmine", "ylang ylang", "mimosa"]
BASE_NOTES = ["patchouli", "white musk", "vanilla", "vetiver", "tonka",
              "opoponax"]


def main() -> int:
    text = RECIPE.strip()

    # Self-check 1: the gate — 1 to 280 characters, not only whitespace.
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280 chars"
    assert text.strip(), "entry is only whitespace"

    # Self-check 2: fidelity — all 14 public notes are named.
    for note in TOP_NOTES + HEART_NOTES + BASE_NOTES:
        assert note in text, f"public note missing from the recipe: {note}"

    # Self-check 3: the recipe gives proportions, a maceration step and
    # a safety note, and names the scent it recreates.
    assert "Madam Moiselle" in text, "recipe must name Madam Moiselle"
    assert "Macerate 4wk" in text, "maceration step missing"
    assert "patch-test" in text, "safety note missing"

    # Self-check 4: the drops add up — 62 drops of oil in 30ml alcohol.
    assert 10 + 8 + 6 + 4 + 6 + 5 + 4 + 3 + 4 + 3 + 3 + 2 + 2 + 2 == 62, (
        "drop counts do not add up to 62"
    )

    # Self-check 5: every note carries its drop count right beside it,
    # so the proportions are usable, not just a name list.
    for note, drops in [("bergamot", 10), ("orange", 8), ("mandarin", 6),
                        ("orange blossom", 4), ("Turkish rose", 6),
                        ("jasmine", 5), ("ylang ylang", 4), ("mimosa", 3),
                        ("patchouli", 4), ("white musk", 3), ("vanilla", 3),
                        ("vetiver", 2), ("tonka", 2), ("opoponax", 2)]:
        assert f"{note} {drops}" in text, (
            f"proportion missing for {note}: expected '{note} {drops}'"
        )

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Self-check 6: round-trip — what landed on disk is exactly the recipe.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch: file differs from the recipe"
    assert written.encode("utf-8"), "entry must be valid UTF-8 text"

    print(f"Wrote {len(text)} chars to {out_path}:")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
