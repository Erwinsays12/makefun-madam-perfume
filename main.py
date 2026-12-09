"""Madam Moiselle perfume DIY recipe entry.

Writes the winning recipe text to /output/entry.txt.
Deterministic: no clock, network, or random input.

The recipe is built from structured data: each olfactory phase
(top / heart / base) is a table of (note, drops) pairs, and a small
render function joins them into the final one-paragraph text.
"""

import os

SOLVENT = "30ml alcohol"

# Notes per phase: (note name, drops). A drops value of None means the
# note is listed once without a number, as in "1 each" for the base.
PHASES = [
    ("Top", [
        ("orange", 3),
        ("mandarin", 2),
        ("bergamot", 2),
        ("orange blossom", 1),
    ]),
    ("Heart", [
        ("Turkish rose", 2),
        ("jasmine", 2),
        ("ylang ylang", 2),
        ("mimosa", 1),
    ]),
    ("Base", [
        ("patchouli", None),
        ("white musk", None),
        ("vanilla", None),
        ("vetiver", None),
        ("tonka", None),
        ("opoponax", None),
    ]),
]

CURE = "Macerate 4 wks, shake daily. Patch-test; avoid eyes."


def render_phase(name, notes):
    """Render one phase, e.g. 'Top: orange 3, mandarin 2'."""
    parts = []
    for note, drops in notes:
        parts.append(f"{note} {drops}" if drops is not None else note)
    text = ", ".join(parts)
    if all(drops is None for _, drops in notes):
        text += " 1 each"
    return f"{name}: {text}"


def render_recipe():
    """Render the full recipe text from the structured data."""
    phases = "; ".join(render_phase(name, notes) for name, notes in PHASES)
    return f"DIY Madam Moiselle: {SOLVENT}. {phases}. {CURE}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(render_recipe())


if __name__ == "__main__":
    main()
