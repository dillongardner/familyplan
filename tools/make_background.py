"""Tile the photos in assets/IMG_*.jpeg into assets/background.jpg.

Usage: pip install pillow && python tools/make_background.py
"""
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
COLS, TILE = 5, 400

# Hand-picked square crops (x, y, side), in pixels of a 700px-long-edge preview
# of each EXIF-rotated photo, so every tile frames the cat deliberately.
CROPS = {
    "IMG_0368": (0, 50, 525), "IMG_0971": (290, 100, 400), "IMG_1002": (140, 60, 450),
    "IMG_1033": (175, 0, 525), "IMG_1293": (175, 0, 525), "IMG_1374": (60, 0, 525),
    "IMG_1397": (0, 20, 525), "IMG_1491": (175, 0, 525), "IMG_1610": (20, 0, 525),
    "IMG_1644": (0, 125, 400), "IMG_1741": (150, 0, 525), "IMG_1768": (100, 0, 525),
    "IMG_1800": (90, 0, 525), "IMG_1944": (0, 115, 525), "IMG_1954": (75, 160, 450),
    "IMG_1995": (280, 105, 420), "IMG_1997": (0, 160, 525), "IMG_2018": (30, 230, 400),
    "IMG_2029": (50, 220, 420), "IMG_7027": (0, 90, 525),
}

files = sorted((ROOT / "assets").glob("IMG_*"))
rows = -(-len(files) // COLS)
sheet = Image.new("RGB", (COLS * TILE, rows * TILE), "black")
for i, f in enumerate(files):
    im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    k = max(im.size) / 700
    x, y, side = (round(v * k) for v in CROPS[f.name.split()[0]])
    im = im.crop((x, y, x + side, y + side)).resize((TILE, TILE), Image.LANCZOS)
    sheet.paste(im, ((i % COLS) * TILE, (i // COLS) * TILE))
sheet.save(ROOT / "assets" / "background.jpg", quality=85, optimize=True)
print(f"{len(files)} photos -> {COLS}x{rows} grid, {sheet.size}")
