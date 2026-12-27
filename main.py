"""Penguin night shift at a tiny lighthouse: one image entry.

Push v2 after round 1 placed 469th of 1,081: the penguin now fills the
frame in a droopy nightcap and scarf, half-asleep, polishing the lamp of
a lighthouse barely taller than itself while holding a mug of cocoa.
The beam sweeps to sleepy sailboats whose sails droop like closed
eyelids, so the whole story reads at thumbnail size with no caption.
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
