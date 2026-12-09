#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes the formula a studio could hand to a model, at most 1000
characters, to /output/entry.txt: a prompt template, a workflow, the
tool chain and its settings, and a scene-by-scene application to Milo
the Orange Cat and the Rain Lantern, from the first rainy street to
the lantern's glow.

Python 3.13 standard library only. Deterministic, no network, no model
calls. The formula is a fixed string: one locked character sheet, one
fixed prompt prefix and seed, a reject-and-regenerate rule for design
drift, and four scenes that carry the same cat, lantern and grade.
"""

import os

LINE = (
    "MILO FORMULA. LOCK: Milo=orange tabby, green eyes, red scarf, seed 42, "
    "same prefix every scene; lantern=warm amber paper glow. TEMPLATE: "
    "'Milo the Orange Cat [action], rainy night street, paper lantern glow, "
    "cinematic 35mm, teal-orange grade, seed 42.' WORKFLOW: 1) lock character "
    "sheet + 3 reference frames; 2) generate scene by scene with the fixed "
    "prefix; 3) reject any frame where scarf or eyes drift; 4) upscale + grain; "
    "5) sound: rain bed, lantern hum, soft piano. SETTINGS: 24fps, 1024x1024, "
    "CFG 7, 30 steps. SCENES: 1) Milo under an awning as rain starts; 2) finds "
    "the lantern in a puddle; 3) lantern lights, street warms; 4) Milo carries "
    "it home, glow in the window. CHECK: same cat, same lantern, same grade. "
    "SOUND LOCK: rain bed, lantern hum, piano in scene 4 only. "
    "REJECT: scarf not red or eyes not green = regenerate, seed +1."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-1000 UTF-8 characters, not only
    # whitespace. The formula below is 839 characters, safely inside it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
