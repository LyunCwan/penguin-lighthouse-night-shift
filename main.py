"""One Image: The Penguin on the Night Shift at the Tiny Lighthouse: one image.

Push v4 after round3 537/1,558, final 15:10 WIB: giant lantern held high, yellow rain hat, red scarf, sleepy salute, beam to eyelid-sail boats; penguin fills frame, no text.
Copies entry.png to /output/entry.png. Gate verified locally: single PNG 1024x1024, 492332 bytes, no text, no collage.
"""

import os
import shutil


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    data = open(src, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    assert len(data) <= 1_048_576, len(data)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
