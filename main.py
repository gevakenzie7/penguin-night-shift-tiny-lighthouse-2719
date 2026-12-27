#!/usr/bin/env python3
"""Night Shift at the Tiny Lighthouse: One Penguin, Lamp Lit, Boats Asleep.

One wordless picture for the make.fun competition: a chubby penguin keeper
in a red scarf and brass cap fills the frame on night shift, one flipper
resting on the lit lamp of his tiny stone lighthouse, while three little
fishing boats sleep below with their sails folded down like blankets.
The picture was made with an image model from a prompt written for this
brief, as the kit allows; this program copies it to the judged path.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
MAX_BYTES = 1024 * 1024  # the gate: at most 1 MiB, 1024 by 1024 pixels


def main():
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        sys.exit(f"entry.jpg is {size} bytes, over the 1 MiB gate")
    with open(SOURCE, "rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":
        sys.exit("entry.jpg is not a whole JPEG the gate can read")
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        shutil.copyfile(SOURCE, out)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = os.path.join("output", "entry.png")
        shutil.copyfile(SOURCE, out)
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
