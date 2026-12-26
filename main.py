"""Eight Arms, One Ramen Pot.

A focused octopus chef in a headband runs the whole ramen
kitchen at once: noodles up, broth ladled, gyoza flipped,
menu held, bell within reach. The square picture beside
this file carries the scene; this program checks it is a
whole image under the size cap and copies it unchanged
to /output/entry.png for the judge.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_IMAGE = HERE / "entry.png"
OUTPUT_DIR = Path("/output")
OUTPUT_IMAGE = OUTPUT_DIR / "entry.png"
MAX_IMAGE_BYTES = 1048576
IMAGE_SIGNATURES = (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")


def check_ramen_kitchen(path):
    """All eight arms accounted for: image present, whole, in cap."""
    if not path.is_file():
        raise FileNotFoundError(f"the ramen pot vanished: {path}")
    size = path.stat().st_size
    if size > MAX_IMAGE_BYTES:
        raise ValueError(f"kitchen picture is {size} bytes, too large")
    with path.open("rb") as handle:
        header = handle.read(8)
    if not any(header.startswith(sig) for sig in IMAGE_SIGNATURES):
        raise ValueError("the pot holds something that is not an image")
    return size


def main():
    size = check_ramen_kitchen(SOURCE_IMAGE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_IMAGE)
    # Order up: the bowl leaves the counter still steaming.
    print(f"eight arms, one ramen pot: {size} bytes, served steaming")


if __name__ == "__main__":
    main()
