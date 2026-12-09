"""Madam Moiselle perfume DIY recipe entry.

Writes the winning recipe text to /output/entry.txt.
Deterministic: no clock, network, or random input.
"""

import os

RECIPE = (
    "DIY Madam Moiselle: 30ml alcohol. "
    "Top: orange 3, mandarin 2, bergamot 2, orange blossom 1; "
    "Heart: Turkish rose 2, jasmine 2, ylang ylang 2, mimosa 1; "
    "Base: patchouli, white musk, vanilla, vetiver, tonka, opoponax 1 each. "
    "Macerate 4 wks, shake daily. Patch-test; avoid eyes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
