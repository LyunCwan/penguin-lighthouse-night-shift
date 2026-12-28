"""Penguin night shift at a tiny lighthouse: one image entry.

Push v3 after round 2 placed 448th of 1,283: richer storybook craft,
the penguin fills the frame mid-yawn in nightcap and scarf, polishing
cloth in one flipper and an oversized cocoa mug in the other, beside a
lighthouse barely taller than itself. The beam reaches sleepy sailboats
whose sails carry closed eyelids, one boat in its own nightcap, so the
whole story reads at thumbnail size with no caption.
Copies entry.png to /output/entry.png. Gate verified locally: single
PNG 1024x1024, under 1 MiB, no text, no collage.
"""

import os
import shutil


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
