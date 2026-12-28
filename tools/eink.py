"""Turn an image into a 4-grey e-paper picture (Atkinson dithering).

    python3 tools/eink.py in.png out.png --width 320 [--gamma 1.0] [--contrast 1.0]

Needs the compiled dither tool: gcc -O3 -o /tmp/dither tools/dither.c
The output is an indexed PNG in the site's four greys, one dither dot per CSS pixel.
"""
import argparse, os, subprocess, tempfile
from PIL import Image, ImageOps, ImageEnhance

# ink, slate, ash, paper: the same four greys as assets/site.css
PALETTE = [(0x1F, 0x20, 0x1E), (0x5A, 0x5B, 0x57), (0x9C, 0x9D, 0x98), (0xE7, 0xE8, 0xE3)]
DITHER = os.environ.get("DITHER", "/tmp/dither")


def eink(img, width=None, gamma=1.0, contrast=1.0):
    img = ImageOps.exif_transpose(img).convert("RGB")
    if width and img.width != width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    g = img.convert("L")
    if contrast != 1.0:
        g = ImageEnhance.Contrast(g).enhance(contrast)
    if gamma != 1.0:
        g = g.point(lambda v: round(255 * (v / 255) ** gamma))
    with tempfile.TemporaryDirectory() as d:
        src, dst = os.path.join(d, "in.pgm"), os.path.join(d, "out.pgm")
        g.save(src)
        subprocess.run([DITHER, src, dst], check=True)
        idx = Image.open(dst)
        idx.load()
    out = Image.new("P", idx.size)
    out.putdata(list(idx.get_flattened_data()) if hasattr(idx, "get_flattened_data") else list(idx.getdata()))
    out.putpalette([c for rgb in PALETTE for c in rgb])
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("src"); a.add_argument("dst")
    a.add_argument("--width", type=int); a.add_argument("--gamma", type=float, default=1.0)
    a.add_argument("--contrast", type=float, default=1.0)
    o = a.parse_args()
    eink(Image.open(o.src), o.width, o.gamma, o.contrast).save(o.dst)
