"""Penguin night shift at tiny lighthouse: one image entry, copies entry.png to /output."""

import os, shutil

# gate: single PNG <=1024x1024 and <=1MiB, no text, no collage; penguin polishing lamp, sleepy boats in beam


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
