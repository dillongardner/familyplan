"""Tile the photos in assets/IMG_*.jpeg into assets/background.jpg.

Usage: pip install pillow && python tools/make_background.py
"""
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
COLS, TILE = 5, 400

files = sorted((ROOT / "assets").glob("IMG_*"))
rows = -(-len(files) // COLS)
sheet = Image.new("RGB", (COLS * TILE, rows * TILE), "black")
for i, f in enumerate(files):
    im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    # centering biased upward so faces in portrait shots survive the square crop
    im = ImageOps.fit(im, (TILE, TILE), Image.LANCZOS, centering=(0.5, 0.35))
    sheet.paste(im, ((i % COLS) * TILE, (i // COLS) * TILE))
sheet.save(ROOT / "assets" / "background.jpg", quality=85, optimize=True)
print(f"{len(files)} photos -> {COLS}x{rows} grid, {sheet.size}")
