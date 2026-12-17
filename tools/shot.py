#!/usr/bin/env python3
"""Turn an app screenshot PNG into the page's screenshot file.

Usage: python3 tools/shot.py <screenshot.png> <app-folder>/shots/<NN>.webp [--crop L,T,R,B]

Pages show every screenshot at 600 x 1304 (any iPhone portrait capture fits).
Replacing a screenshot is a file swap: write the new capture over the same NN.webp name,
then check that the caption under it in index.html still describes it.
--crop cuts the screen out of a framed store image first (pixel box, right/bottom exclusive).
"""
import sys
from PIL import Image

W, H = 600, 1304


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    src, dst = argv[1], argv[2]
    im = Image.open(src).convert("RGB")
    if "--crop" in argv:
        box = tuple(int(v) for v in argv[argv.index("--crop") + 1].split(","))
        im = im.crop(box)
    ratio = im.width / im.height
    if abs(ratio - W / H) > 0.01:
        sys.exit(f"{src}: {im.width}x{im.height} is not an iPhone portrait screenshot (ratio {ratio:.3f})")
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=80, method=6)
    print(f"{dst}: {W}x{H}")


if __name__ == "__main__":
    main(sys.argv)
